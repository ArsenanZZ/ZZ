#!/usr/bin/env python3
"""Refresh the first public uploads page. Preserve older and hand-reviewed videos."""
import argparse
import datetime as dt
import json
import os
from pathlib import Path
import re
import shutil
import socket
import subprocess
import tempfile
import time
from urllib.error import URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

UID = "320031662"
NAME = "阿森男"
PAGE = f"https://space.bilibili.com/{UID}/upload/video"
OUTPUT = Path("journal/updates/bilibili.js")
LIVE = "https://zhennanzhang.com/" + OUTPUT.as_posix()
BVID = re.compile(r"BV[1-9A-HJ-NP-Za-km-z]{10}")
DURATION = re.compile(r"(?:\d{1,3}:)?\d{1,3}:[0-5]\d")
CDN_COVER = re.compile(r"https://i[012]\.hdslb\.com/bfs/archive/[a-zA-Z0-9_.@-]+")
LOCAL_COVER = re.compile(r"/assets/(?:[\w-]+/)*[\w.-]+\.(?:jpe?g|png|webp)", re.I)

# Only rendered elements within the creator's uploads grid. Other sections also
# use .bili-video-card, including recommendations and the global navigation.
READ_CARDS = r"""
const path = location.pathname;
if (location.origin !== 'https://space.bilibili.com' ||
    !/^\/(?:[a-z]{2}(?:-[A-Za-z]{2,4})?\/)?320031662\/upload\/video\/?$/.test(path))
  throw Error('Unexpected creator page');
const nickname = document.querySelector('.upinfo-detail__top .nickname');
if (!nickname || !nickname.innerText.trim()) return null;
if (nickname.innerText.trim() !== '阿森男') throw Error('Unexpected creator');
const grid = document.querySelector('main.space-main.route_uploadVideo .space-upload .upload-content .video-body .video-list');
if (!grid) return null;
const rows = [];
for (const card of grid.querySelectorAll(':scope > .upload-video-card')) {
  if (!card.getClientRects().length || getComputedStyle(card).visibility === 'hidden') continue;
  const title = card.querySelector('.bili-video-card__title a[href]');
  if (!title || !title.getClientRects().length) continue;
  const clock = card.querySelector('.bili-cover-card__stat:last-child span');
  const cover = card.querySelector('.bili-cover-card__thumbnail img');
  const date = card.querySelector('.bili-video-card__subtitle span');
  rows.push({href: title.href, title: (title.title || title.innerText).trim(),
    duration: clock?.innerText.trim() || '', cover: cover?.getAttribute('src') || '',
    date: date?.innerText.trim() || ''});
}
return rows.length ? rows : null;
"""


def browser_cards():
    """Read the public page using the runner's ordinary ChromeDriver/WebDriver."""
    driver = shutil.which("chromedriver")
    if not driver and os.environ.get("CHROMEWEBDRIVER"):
        driver = str(Path(os.environ["CHROMEWEBDRIVER"]) / "chromedriver")
    if not driver:
        raise RuntimeError("ChromeDriver is unavailable")
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        port = listener.getsockname()[1]
    local = f"http://127.0.0.1:{port}"

    def command(path, body=None, method=None):
        data = None if body is None else json.dumps(body).encode()
        request = Request(local + path, data=data, method=method,
                          headers={"Content-Type": "application/json"})
        with urlopen(request, timeout=38) as response:
            return json.load(response)["value"]

    # The browser gets a temporary home and no Actions credentials or job files.
    with tempfile.TemporaryDirectory() as home, subprocess.Popen(
        [driver, f"--port={port}"], cwd=home, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        env={"PATH": os.defpath + os.pathsep + os.environ.get("PATH", ""),
             "HOME": home, "LANG": "C.UTF-8"},
    ) as server:
        session = None
        try:
            for _ in range(40):
                if server.poll() is not None:
                    raise RuntimeError("ChromeDriver failed to start")
                try:
                    if command("/status")["ready"]:
                        break
                except URLError:
                    pass
                time.sleep(.1)
            capabilities = {"browserName": "chrome", "pageLoadStrategy": "eager",
                            "timeouts": {"pageLoad": 30000, "script": 5000},
                            "goog:chromeOptions": {"args": ["--headless=new", "--window-size=1440,1000"]}}
            session = "/session/" + command("/session", {"capabilities": {"alwaysMatch": capabilities}})["sessionId"]
            command(session + "/url", {"url": PAGE})
            deadline = time.monotonic() + 20
            while time.monotonic() < deadline:
                rows = command(session + "/execute/sync", {"script": READ_CARDS, "args": []})
                if rows:
                    return rows
                time.sleep(.5)
            raise ValueError("No visible creator uploads")
        finally:
            try:
                if session:
                    command(session, method="DELETE")
            finally:
                server.terminate()


def cover_url(value):
    if value.startswith("//"):
        value = "https:" + value
    return value if CDN_COVER.fullmatch(value) or LOCAL_COVER.fullmatch(value) else ""


def parse_cards(cards):
    rows = []
    seen = set()
    for card in cards:
        link = urlsplit(card["href"])
        path = re.fullmatch(r"/(?:[a-z]{2}(?:-[A-Za-z]{2,4})?/)?video/([^/]+)/?", link.path)
        if link.scheme != "https" or link.netloc != "www.bilibili.com" or not path:
            continue
        bvid = path[1]
        title = card["title"].strip()
        if not BVID.fullmatch(bvid) or bvid in seen or not title or len(title) > 500:
            continue
        seen.add(bvid)
        duration = card.get("duration", "")
        row = {"bvid": bvid, "title": title, "duration": duration if DURATION.fullmatch(duration) else ""}
        cover = cover_url(card.get("cover", ""))
        if CDN_COVER.fullmatch(cover):
            row["cover"] = cover
        date = re.fullmatch(r"(\d{4})年(\d{1,2})月(\d{1,2})日", card.get("date", ""))
        if date:
            try:
                row["published"] = dt.date(*map(int, date.groups())).isoformat()
            except ValueError:
                pass
        rows.append(row)
    if not rows:
        raise ValueError("No valid creator video links")
    return rows


def snapshot(text):
    match = re.fullmatch(r"\s*window\.ZZBilibili\s*=\s*(\{.*\})\s*;\s*", text, re.S)
    if not match:
        raise ValueError("Unrecognized Bilibili snapshot")
    payload = json.loads(match[1])
    if payload["uid"] != UID or payload["name"] != NAME:
        raise ValueError("Unexpected snapshot creator")
    seen = set()
    rows = payload["videos"]
    if not isinstance(rows, list) or not rows:
        raise ValueError("Missing Bilibili uploads")
    for row in rows:
        if (not BVID.fullmatch(row["bvid"]) or row["bvid"] in seen
                or not isinstance(row["title"], str) or not row["title"].strip() or len(row["title"]) > 500
                or not isinstance(row["duration"], str) or (row["duration"] and not DURATION.fullmatch(row["duration"]))
                or ("cover" in row and (not row["cover"] or cover_url(row["cover"]) != row["cover"]))
                or ("yt" in row and not re.fullmatch(r"[A-Za-z0-9_-]{11}", row["yt"]))
                or set(row) - {"bvid", "title", "duration", "cover", "yt", "published"}):
            raise ValueError("Invalid Bilibili upload")
        if "published" in row:
            dt.date.fromisoformat(row["published"])
        seen.add(row["bvid"])
    return rows


def reviewed_history(previous, seed):
    reviewed = {v["bvid"]: v for v in seed}
    seen = {v["bvid"] for v in previous}
    history = []
    for record in previous:
        row = record.copy()
        for key in ("yt", "cover", "duration", "published"):
            value = reviewed.get(row["bvid"], {}).get(key)
            if value:
                row[key] = value
        history.append(row)
    # A newly reviewed seed may itself be ahead of production. Insert its
    # missing rows before their next shared upload, preserving both timelines.
    before = {}
    missing = []
    for row in seed:
        if row["bvid"] not in seen:
            missing.append(row)
        elif missing:
            before[row["bvid"]] = missing
            missing = []
    if not before and len(missing) == len(seed) and history:
        if seed[0].get("published", "") > history[0].get("published", "9999"):
            return missing + history
    ordered = []
    for row in history:
        ordered.extend(before.get(row["bvid"], ()))
        ordered.append(row)
    return ordered + missing


def merge(cards, history):
    known = {v["bvid"]: v for v in history}
    if not cards or len(cards) < min(10, len(history)):
        raise ValueError("Incomplete upload grid")
    visible = {}
    for card in cards:
        row = card.copy()
        prior = known.get(card["bvid"], {})
        for key in ("yt", "cover", "duration", "published"):
            if prior.get(key):
                row[key] = prior[key]
        visible[row["bvid"]] = row
    if visible.keys() <= known.keys():
        return [visible.get(v["bvid"], v) for v in history]
    # An older cached page can start below the newest upload. Keep that newer
    # prefix, and never discard previously verified rows beyond the first page.
    first_match = next((i for i, v in enumerate(history) if v["bvid"] in visible), None)
    if first_match is None:
        newest = cards[0].get("published")
        first_match = 0
        if newest:
            while first_match < len(history) and history[first_match].get("published", "") > newest:
                first_match += 1
    result = history[:first_match] + list(visible.values())
    result.extend(v for v in history[first_match:] if v["bvid"] not in visible)
    return result


def serialize(rows):
    text = json.dumps({"uid": UID, "name": NAME, "videos": rows}, ensure_ascii=False, indent=2)
    return "window.ZZBilibili=" + text.replace("<", "\\u003c") + ";\n"


def write(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as temp:
        temp.write(serialize(rows))
    os.chmod(temp.name, 0o644)
    os.replace(temp.name, path)


def read_file(path):
    if path and path.is_file():
        try:
            return snapshot(path.read_text(encoding="utf-8"))
        except (OSError, ValueError, TypeError, KeyError) as error:
            print(f"Ignoring invalid snapshot file ({type(error).__name__}).")
    return None


def read_deployed():
    request = Request(LIVE, headers={"Cache-Control": "no-cache"})
    with urlopen(request, timeout=15) as response:
        data = response.read(3_000_001)
    if len(data) > 3_000_000:
        raise ValueError("Snapshot too large")
    return snapshot(data.decode("utf-8"))


def status(message):
    print(message)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as stream:
            print(message, file=stream)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--probe", action="store_true")
    parser.add_argument("--candidate", type=Path, help="transfer a changed, verified probe to the build")
    parser.add_argument("--from-probe", type=Path, help="use a validated snapshot from the daily check")
    parser.add_argument("--backup", type=Path, help="preserve the last known catalog across builds")
    parser.add_argument("--install", type=Path, help="install the read-only job's artifact without opening Chrome")
    args = parser.parse_args()
    seed = snapshot(OUTPUT.read_text(encoding="utf-8"))
    if args.install:
        artifact = read_file(args.install)
        if artifact:
            rows = reviewed_history(artifact, seed)
            write(OUTPUT, rows)
            status(f"Bilibili: installed {len(rows)} validated uploads.")
            return

    backup = read_file(args.backup)
    try:
        previous = read_deployed()
    except (OSError, ValueError, TypeError, KeyError) as error:
        print(f"Deployed snapshot unavailable ({type(error).__name__}).")
        if args.probe:
            report_change(False)
            status("Bilibili: carried forward. The deployed catalog could not be compared.")
            return
        previous = backup or seed
    history = reviewed_history(previous, backup) if backup else previous
    history = reviewed_history(history, seed)
    rows = history
    state = "carried forward"
    if not args.install:
        try:
            probed = read_file(args.from_probe)
            cards = probed or parse_cards(browser_cards())
            rows = merge(cards, history)
            state = "refreshed" if rows != previous else "unchanged"
        except (OSError, ValueError, RuntimeError, KeyError, TypeError) as error:
            print(f"Public creator grid unavailable ({type(error).__name__}); keeping known uploads.")
    changed = rows != previous
    if args.probe:
        if changed and args.candidate:
            write(args.candidate, rows)
        report_change(changed)
    else:
        write(OUTPUT, rows)
        if args.backup:
            write(args.backup, rows)
    status(f"Bilibili: {state} ({len(rows)} uploads).")


def report_change(changed):
    line = f"changed={str(changed).lower()}"
    print(line)
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as stream:
            print(line, file=stream)


if __name__ == "__main__":
    main()
