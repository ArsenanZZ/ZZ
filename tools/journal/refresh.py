#!/usr/bin/env python3
"""Update the ArsenanRunRun metadata in the deployment workspace only.

Run at the repository root. The scheduled --probe compares a validated
production snapshot against YouTube and writes only the changed flag to
GITHUB_OUTPUT. Pages builds update journal/updates/latest.js before rsync.
No Git write or YouTube API key is required. The repository copy is a reviewed
fallback, and past additions roll forward from the deployed snapshot.
"""
import argparse
import concurrent.futures
import datetime as dt
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import time
from urllib.parse import parse_qs, urlsplit
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

CHANNEL = "UCoTJfgLcxRalNOQyvK6LnlQ"
FEED = "https://www.youtube.com/feeds/videos.xml?channel_id=" + CHANNEL
OUTPUT = Path("journal/updates/latest.js")
LIVE = "https://zhennanzhang.com/journal/updates/latest.js"
PREFIX = "window.ZZLatest = "
ATOM = "{http://www.w3.org/2005/Atom}"
YT = "{http://www.youtube.com/xml/schemas/2015}"
ID = re.compile(r"[A-Za-z0-9_-]{11}")
DURATION = re.compile(r"(?:\d+:)?\d+:[0-5]\d")
ORIENTATIONS = ("portrait", "landscape", "unknown")


def download(url, limit):
    request = Request(url, headers={"Accept-Encoding": "identity", "Cache-Control": "no-cache"})
    with urlopen(request, timeout=15) as response:
        if response.status != 200:
            raise ValueError(f"Unexpected HTTP status {response.status}")
        data = response.read(limit + 1)
    if len(data) > limit:
        raise ValueError("Response is too large")
    return data


def get_feed():
    for attempt in range(3):
        try:
            return download(FEED, 2_000_000)
        except OSError:
            if attempt == 2:
                raise
            time.sleep(attempt + 1)


def verify_author(node):
    uri = node.findtext(ATOM + "author/" + ATOM + "uri", "").strip()
    if uri and uri.rstrip("/") != "https://www.youtube.com/channel/" + CHANNEL:
        raise ValueError("Unexpected YouTube author")


def parse_feed(xml):
    root = ET.fromstring(xml)
    # YouTube can omit the UC prefix on the feed itself, never on its entries.
    channel = root.findtext(YT + "channelId", "").strip()
    if root.tag != ATOM + "feed" or channel not in (CHANNEL, CHANNEL[2:]):
        raise ValueError("Unexpected YouTube feed or channel")
    verify_author(root)
    items = []
    seen = set()
    for entry in root.findall(ATOM + "entry"):
        video_id = entry.findtext(YT + "videoId", "").strip()
        if entry.findtext(YT + "channelId") != CHANNEL:
            raise ValueError("Entry belongs to another channel")
        verify_author(entry)
        if not ID.fullmatch(video_id) or video_id in seen:
            raise ValueError("Invalid or repeated video ID")
        if entry.findtext(ATOM + "id") != "yt:video:" + video_id:
            raise ValueError("Mismatched entry ID")
        seen.add(video_id)
        link = entry.find(ATOM + "link[@rel='alternate']")
        target = urlsplit(link.get("href", "") if link is not None else "")
        short = target.path.rstrip("/") == "/shorts/" + video_id
        watch = target.path == "/watch" and parse_qs(target.query).get("v") == [video_id]
        if target.scheme != "https" or target.netloc != "www.youtube.com" or not (watch or short):
            raise ValueError("Unexpected video destination for " + video_id)
        title = entry.findtext(ATOM + "title", "").strip()
        when = entry.findtext(ATOM + "published", "").strip()
        published = dt.datetime.fromisoformat(when.replace("Z", "+00:00"))
        if not title or published.tzinfo is None:
            raise ValueError("Missing title or publication time for " + video_id)
        items.append(dict(id=video_id, title=title, published=published.astimezone(
            dt.timezone.utc).isoformat().replace("+00:00", "Z"),
            orientation="unknown", short=short, duration=""))
    if not items:
        raise ValueError("Feed has no entries")
    return sorted(items, key=lambda item: item["published"], reverse=True)


def snapshot(text):
    # Never execute JavaScript downloaded from the public website.
    text = text.strip()
    if not text.startswith(PREFIX) or not text.endswith(";"):
        raise ValueError("Unrecognized latest.js format")
    payload = json.loads(text[len(PREFIX):-1])
    records = payload["videos"]
    dt.date.fromisoformat(payload["checked"])
    if not isinstance(records, list) or not records:
        raise ValueError("Missing video list")
    cached = {}
    for video in records:
        key = video["id"]
        if (not ID.fullmatch(key) or key in cached or video["orientation"] not in ORIENTATIONS
                or (video["duration"] and not DURATION.fullmatch(video["duration"]))):
            raise ValueError("Invalid local video metadata")
        if (type(video["short"]) is not bool or type(video["title"]) is not str
                or not video["title"].strip() or type(video["duration"]) is not str
                or not video["published"].endswith("Z")):
            raise ValueError("Incorrect video metadata")
        dt.datetime.fromisoformat(video["published"][:-1] + "+00:00")
        cached[key] = {k: video[k] for k in
                       ("id", "title", "published", "orientation", "short", "duration")}
    rows = sorted(cached.values(), key=lambda v: v["published"], reverse=True)
    return {"checked": payload["checked"], "videos": rows}


def duration(raw):
    seconds = int(raw or 0)
    if seconds <= 0:
        return ""
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    if hours:
        return f"{hours}:{minutes:02}:{seconds:02}"
    return f"{minutes}:{seconds:02}"


def player_metadata(html, video_id):
    match = re.search(r"\bytInitialPlayerResponse\s*=\s*(?=\{)", html)
    if not match:
        return "unknown", ""
    player, _ = json.JSONDecoder().raw_decode(html, match.end())
    detail = player.get("videoDetails", {})
    if detail.get("videoId") != video_id or detail.get("channelId") != CHANNEL:
        return "unknown", ""
    # Feed thumbnail and oEmbed dimensions describe their containers, not the
    # video. Shorts may also be square, so the URL alone is insufficient.
    media = player.get("streamingData", {})
    shapes = set()
    for variant in media.get("adaptiveFormats", []) + media.get("formats", []):
        w, h = variant.get("width"), variant.get("height")
        if type(w) is int and type(h) is int and min(w, h) > 0:
            shapes.add("portrait" if w < h else "landscape" if w > h else "unknown")
    orientation = shapes.pop() if len(shapes) == 1 else "unknown"
    return orientation, duration(detail.get("lengthSeconds"))


def inspect_video(video_id):
    try:
        page = download("https://www.youtube.com/watch?v=" + video_id, 6_000_000)
        return player_metadata(page.decode("utf-8"), video_id)
    except (OSError, ValueError, TypeError, AttributeError, KeyError) as error:
        print(f"{video_id}: metadata unavailable ({error})", file=sys.stderr)
        return "unknown", ""


def enrich(items, cached, *, network):
    pending = []
    for item in items:
        old = cached.get(item["id"])
        if old:
            item["orientation"] = old["orientation"]
            item["duration"] = old["duration"]
        if item["orientation"] == "unknown" or not item["duration"]:
            pending.append(item)
    if network and pending:
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
            details = pool.map(inspect_video, [row["id"] for row in pending])
            for item, (orientation, clock) in zip(pending, details):
                if item["orientation"] == "unknown":
                    item["orientation"] = orientation
                if not item["duration"]:
                    item["duration"] = clock


def publish(path, payload):
    text = json.dumps(payload, ensure_ascii=True, indent=2)
    text = PREFIX + text.replace("<", "\\u003c").replace(">", "\\u003e") + ";\n"
    temp = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                         prefix=".latest-", delete=False) as stream:
            temp = Path(stream.name)
            stream.write(text)
            stream.flush()
            os.fsync(stream.fileno())
        if os.name != "nt":
            temp.chmod(0o644)
        os.replace(temp, path)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


def candidate(xml, previous, seed, *, network=True):
    rows = parse_feed(xml)
    old = previous["videos"]
    if rows[0]["published"] < old[0]["published"]:
        raise ValueError("Channel response is older than the deployed snapshot")
    if len(rows) < min(15, len(old)):
        raise ValueError("Incomplete channel response")
    known = {v["id"]: v for v in old}
    # Preserve hand-reviewed classifications from the repository.
    for v in seed["videos"]:
        if v["orientation"] != "unknown":
            known[v["id"]] = v
    enrich(rows, known, network=network)
    # The public Atom feed is a rolling window. Keep earlier uploads beyond
    # the window so names and links do not disappear after 15 new videos.
    ids = {v["id"] for v in rows}
    earliest = rows[-1]["published"]
    rows.extend(v for v in old if v["published"] < earliest and v["id"] not in ids)
    if rows == old:
        return previous
    return {"checked": dt.datetime.now(dt.timezone.utc).date().isoformat(), "videos": rows}


def read_live():
    for attempt in range(2):
        try:
            return snapshot(download(LIVE, 2_000_000).decode("utf-8"))
        except OSError as exc:
            # A new site will not yet have a public copy.
            if attempt or getattr(exc, "code", None) == 404:
                raise
            time.sleep(2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--probe", action="store_true", help="check for changes without writing the feed")
    args = parser.parse_args()
    seed = snapshot(OUTPUT.read_text(encoding="utf-8"))
    try:
        previous = read_live()
    except Exception as exc:
        if args.probe:
            # No reliable comparison, so never request a blind redeployment.
            raise
        print(f"Public snapshot unavailable ({type(exc).__name__}). Using bundled metadata.")
        previous = seed
    try:
        next_feed = candidate(get_feed(), previous, seed)
    except Exception as exc:
        if args.probe:
            raise
        print(f"Feed unavailable or incomplete ({type(exc).__name__}). Keeping last valid metadata.")
        next_feed = previous
    changed = next_feed["videos"] != previous["videos"]
    if args.probe:
        flag = "changed=" + str(changed).lower()
        print(flag)
        if os.environ.get("GITHUB_OUTPUT"):
            with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
                print(flag, file=f)
    else:
        publish(OUTPUT, next_feed)
    rows = next_feed["videos"]
    counts = [str(sum(v["orientation"] == k for v in rows)) + " " + k for k in ORIENTATIONS]
    print(f"ArsenanRunRun: {len(rows)} videos, " + ", ".join(counts))
    return 0


if __name__ == "__main__":
    sys.exit(main())


