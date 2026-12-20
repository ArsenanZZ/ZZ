"""Anonymous journal location totals for an Alibaba Cloud FC 3 HTTP trigger."""

import base64
import ipaddress
import json
import os
import re
import time
from collections import Counter
from functools import lru_cache
from pathlib import Path

ORIGIN = "https://zhennanzhang.com"
ENDPOINT = "https://oss-cn-hongkong-internal.aliyuncs.com"
PREFIX = "v1/"
UNKNOWN = ("", "", "")


@lru_cache(maxsize=1)
def published_slugs():
    path = Path(__file__).with_name("slugs.json")
    values = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(values, list) or not values or not all(
        isinstance(s, str) and re.fullmatch(r"[a-z0-9][a-z0-9-]{0,149}", s) for s in values
    ):
        raise ValueError("Invalid route manifest")
    return frozenset(values)


@lru_cache(maxsize=1)
def database():
    import maxminddb
    from geo_database import database_path

    return maxminddb.open_database(str(database_path()))


def locate(peer):
    try:
        address = ipaddress.ip_address(peer)
    except ValueError:
        return UNKNOWN
    if isinstance(address, ipaddress.IPv6Address) and address.ipv4_mapped:
        address = address.ipv4_mapped
    if not address.is_global or address.is_multicast:
        return UNKNOWN
    try:
        record = database().get(str(address)) or {}
    except Exception:
        # Keep the reading when this address or database edition cannot be resolved.
        return UNKNOWN
    country = record.get("country", {}).get("iso_code", "")
    if not re.fullmatch(r"[A-Z]{2}", country) or country in {"XX", "ZZ"}:
        return UNKNOWN
    subdivisions = record.get("subdivisions") or [{}]
    region = subdivisions[0].get("names", {}).get("en", "")
    city = record.get("city", {}).get("names", {}).get("en", "")
    return (country, region, city)


def counter_key(place):
    # All key components come from the bundled database, never from reader input.
    compact = json.dumps(place, ensure_ascii=False, separators=(",", ":")).encode()
    return PREFIX + base64.urlsafe_b64encode(compact).decode("ascii")


def bucket_for(context):
    import oss2

    creds = context.credentials
    auth = oss2.StsAuth(creds.access_key_id, creds.access_key_secret, creds.security_token,
                        auth_version=oss2.AUTH_VERSION_4)
    return oss2.Bucket(auth, ENDPOINT, os.environ["GEO_BUCKET"], connect_timeout=3, region="cn-hongkong")


def increment(bucket, place):
    from oss2.exceptions import NoSuchKey, NotFound, PositionNotEqualToLength

    # The object contains only identical bytes. Its size is the aggregate count.
    # An append is atomic at its exact offset. Retry only a confirmed conflict.
    key = counter_key(place)
    for attempt in range(5):
        try:
            offset = bucket.get_object_meta(key).content_length
        except (NoSuchKey, NotFound):
            offset = 0
        try:
            bucket.append_object(key, offset, b"1")
            return
        except PositionNotEqualToLength:
            if attempt == 4:
                raise
            time.sleep(0.015 * (attempt + 1))


def read_places(bucket):
    places = Counter()
    cursor = ""
    for _ in range(32):
        page = bucket.list_objects_v2(prefix=PREFIX, max_keys=1000, continuation_token=cursor)
        for item in page.object_list:
            raw_key = item.key[len(PREFIX):]
            place = json.loads(base64.urlsafe_b64decode(raw_key))
            if not isinstance(place, list) or len(place) != 3 or not all(isinstance(s, str) for s in place):
                raise ValueError("Invalid aggregate key")
            places[tuple(place)] += item.size
        if not page.is_truncated:
            return places
        if not page.next_continuation_token or page.next_continuation_token == cursor:
            raise ValueError("Invalid aggregate listing")
        cursor = page.next_continuation_token
    raise ValueError("Aggregate listing limit exceeded")


def owner_report(bucket):
    places = read_places(bucket)
    countries = Counter()
    regions = Counter()
    for (code, region, _), views in places.items():
        countries[code] += views
        regions[code, region] += views

    def ranked(groups):
        return sorted(groups.items(), key=lambda row: (-row[1], row[0]))

    return {
        "total": sum(places.values()),
        "countries": [{"code": code, "views": n} for code, n in ranked(countries)],
        "regions": [{"code": code, "region": region, "views": n}
                    for (code, region), n in ranked(regions)],
        "places": [{"code": code, "region": region, "city": city, "views": n}
                   for (code, region, city), n in ranked(places)],
    }


def response(status, data=None):
    headers = {
        "Content-Type": "application/json; charset=utf-8",
        "Access-Control-Allow-Origin": ORIGIN,
        "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
        "Access-Control-Allow-Headers": "Content-Type",
        "Cache-Control": "no-store",
    }
    return {
        "statusCode": status,
        "headers": headers,
        "isBase64Encoded": False,
        "body": json.dumps(data, ensure_ascii=False, separators=(",", ":")) if data is not None else "",
    }


def handler(event, context):
    try:
        req = json.loads(event)
        # Direct FC invocation requires RAM credentials. The public HTTP trigger
        # always wraps its body inside an event; never dispatch on that body.
        if req == {"action": "owner-report"}:
            try:
                return owner_report(bucket_for(context))
            except Exception:
                return {"error": "Report temporarily unavailable"}
        http = req["requestContext"]["http"]
        method, path = http["method"], req["rawPath"]
        headers = {k.lower(): v for k, v in (req.get("headers") or {}).items()}
    except (ValueError, KeyError, TypeError, AttributeError):
        return response(400)
    if path not in {"/health", "/read"}:
        return response(404)
    if "origin" in headers and headers["origin"] != ORIGIN:
        return response(403)
    try:
        if method == "OPTIONS":
            return response(204)
        if method == "GET" and path == "/health":
            published_slugs()
            database()
            bucket_for(context).list_objects_v2(prefix=PREFIX, max_keys=1)
            return response(200, {"ok": True})
        if method != "POST" or path != "/read":
            return response(405)
        if headers.get("origin") != ORIGIN:
            return response(403)
        if (headers.get("content-type") or "").split(";")[0].strip().lower() != "text/plain":
            return response(415)
        slug = req.get("body")
        if not isinstance(slug, str) or len(slug) > 200:
            return response(400)
        if req.get("isBase64Encoded"):
            try:
                slug = base64.b64decode(slug, validate=True).decode("ascii")
            except ValueError:
                return response(400)
        if slug not in published_slugs():
            return response(400)
        increment(bucket_for(context), locate(http.get("sourceIp", "")))
        return response(204)
    except Exception:
        # Do not serialize or log the event, IP, SDK error details, or credentials.
        return response(503)
