"""Build the FC zip from the checked-out routes and the publisher's monthly MMDB."""

import argparse
import datetime
import gzip
import json
import re
import shutil
import tempfile
import urllib.request
import zipfile
from pathlib import Path
from urllib.parse import urlsplit

import maxminddb
import oss2
from importlib.metadata import distribution

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOTICE = """IP Geolocation by DB-IP — https://db-ip.com/
DB-IP City Lite, edition {edition}, distributed under Creative Commons Attribution 4.0.
https://creativecommons.org/licenses/by/4.0/
The compressed database is redistributed unchanged.
"""


def story_slugs(paths_file):
    with paths_file.open(encoding="utf8") as source:
        routes = json.loads(source.readline().removeprefix("window.ZZPaths=").strip().removesuffix(";"))
    slugs = set()
    for key, route in routes.items():
        if re.fullmatch(r"en/story/\d+", key):
            slug = route.rstrip("/").rsplit("/", 1)[-1]
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
                raise ValueError("Invalid published story slug")
            if routes.get(key.replace("en/", "zh/", 1)) != "/zh" + route:
                raise ValueError(f"Missing matching Chinese route for {slug}")
            slugs.add(slug)
    if not slugs:
        raise ValueError("No published stories")
    return sorted(slugs)


def download_database(path, edition):
    url = f"https://download.db-ip.com/free/dbip-city-lite-{edition}.mmdb.gz"
    request = urllib.request.Request(url, headers={
        "User-Agent": "ArsenanZZ/ZZ monthly database build (https://github.com/ArsenanZZ/ZZ)"
    })
    with urllib.request.urlopen(request, timeout=90) as source:
        if urlsplit(source.url).scheme != "https" or urlsplit(source.url).hostname != "download.db-ip.com":
            raise ValueError("Unexpected DB-IP download host")
        with path.open("wb") as output:
            shutil.copyfileobj(source, output)
    # Check gzip integrity, MMDB family and file metadata before deploying a new edition.
    unpacked = path.with_suffix("")
    with gzip.open(path, "rb") as source, unpacked.open("wb") as output:
        shutil.copyfileobj(source, output)
    with maxminddb.open_database(str(unpacked)) as reader:
        metadata = reader.metadata()
        if "city" not in metadata.database_type.lower() or metadata.ip_version != 6:
            raise ValueError("Not a city database with IPv4/IPv6 support")
    unpacked.unlink()


def build(destination):
    edition = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m")
    with tempfile.TemporaryDirectory() as temp:
        database = Path(temp) / "dbip-city-lite.mmdb.gz"
        download_database(database, edition)
        with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED) as bundle:
            bundle.write(database, database.name, compress_type=zipfile.ZIP_STORED)
            for name in ("index.py", "geo_database.py"):
                bundle.write(HERE / name, name)
            bundle.writestr("slugs.json", json.dumps(story_slugs(ROOT / "journal/js/paths.js")))
            bundle.writestr("DB-IP-LICENSE.txt", NOTICE.format(edition=edition))
            # maxminddb has a supported pure-Python reader. Do not ship the runner's ABI-specific extension.
            for dependency in (maxminddb, oss2):
                package = Path(dependency.__file__).parent
                for module in sorted(package.rglob("*.py")):
                    bundle.write(module, module.relative_to(package.parent))
                dist = distribution(dependency.__name__)
                for entry in dist.files:
                    if ".dist-info/" in str(entry) and (entry.name == "METADATA" or "LICENSE" in entry.name.upper()):
                        bundle.write(dist.locate_file(entry), str(entry))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("zip", type=Path)
    build(parser.parse_args().zip)
