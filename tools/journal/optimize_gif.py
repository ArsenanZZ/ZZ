"""Lossless packaging for animated GIFs in the disposable Pages build directory."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

from PIL import Image

MAX_BYTES = 512 * 1024
MAX_AREA = 640**2
MAX_FRAMES = 180
MAX_PIXELS = 12_000_000


def check_size(image, frame_index):
    area = image.width * image.height
    if (image.format != "GIF" or not 0 < area <= MAX_AREA
            or frame_index >= MAX_FRAMES or area * (frame_index + 1) > MAX_PIXELS):
        raise ValueError("unsupported format or over limit")


def identical(source, candidate):
    """Read each fully composited frame, including its alpha channel, in sequence."""
    with ExitStack() as stack:
        a, b = [stack.enter_context(Image.open(p, formats=["GIF"]))
                for p in (source, candidate)]
        if a.size != b.size or a.info.get("loop") != b.info.get("loop"):
            return False
        for i in range(MAX_FRAMES + 1):
            eof = []
            for im in (a, b):
                try:
                    im.seek(i)
                except EOFError:
                    eof.append(True)
                else:
                    check_size(im, i)
                    im.load()
                    eof.append(False)
            if any(eof):
                return all(eof) and i > 0
            if (a.size != b.size or a.info.get("duration") != b.info.get("duration")
                    or a.info.get("comment") != b.info.get("comment")
                    or a.convert("RGBA").tobytes() != b.convert("RGBA").tobytes()):
                return False
    return False


def optimize(path, *, apply=False, executable="gifsicle"):
    """Return input size, accepted size, and status. Only --apply may replace a file."""
    path = Path(path)
    size = 0
    try:
        if path.is_symlink() or not path.is_file() or path.suffix.lower() != ".gif":
            return 0, 0, "skip-path"
        before = path.stat()
        size = before.st_size
        if not 0 < size <= MAX_BYTES:
            return size, size, "skip-limit"
        # Restrict the pass to small animated emblems. Multi-palette race
        # photographs are already tightly packed and stay byte-for-byte intact.
        with Image.open(path, formats=["GIF"]) as image:
            check_size(image, 0)
            transparent = image.info.get("transparency")
            if image.mode != "P" or transparent is None or not image.is_animated:
                return size, size, "not-emblem"
            palette = image.getpalette()
            colors = [tuple(palette[i:i+3]) for i in range(0, len(palette), 3)]
            if transparent >= len(colors):
                return size, size, "not-emblem"
            # Keep even the RGB bytes below fully transparent pixels. Gifsicle's
            # optimizer uses index zero for the first frame's transparent color.
            colors = list(dict.fromkeys([colors[transparent], *colors]))
            check_size(image, image.n_frames - 1)
        with tempfile.TemporaryDirectory(prefix=".gif-", dir=path.parent) as tmp:
            candidate = Path(tmp) / "out.gif"
            cmap = Path(tmp) / "colors.txt"
            cmap.write_text("".join("%d %d %d\n" % rgb for rgb in colors), encoding="ascii")
            command = [executable, "-O3", "--optimize=keep-empty", "--careful",
                       "--use-exact-colormap=" + str(cmap), "-o", str(candidate), str(path.resolve())]
            if os.name == "posix" and shutil.which("prlimit"):
                command = ["prlimit", "--as=536870912", "--cpu=20",
                           "--fsize=" + str(MAX_BYTES), "--"] + command
            run = subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
                                 check=True, timeout=25)
            if run.stderr.strip():
                return size, size, "skip-warning"
            new_size = candidate.stat().st_size
            if not 0 < new_size < size:
                return size, size, "no-gain"
            if not identical(path, candidate):
                return size, size, "skip-difference"
            if apply:
                current = path.stat()
                if (path.is_symlink() or not os.path.samestat(before, current)
                        or before.st_mtime_ns != current.st_mtime_ns or size != current.st_size):
                    return size, size, "skip-changed"
                shutil.copystat(path, candidate)
                os.replace(candidate, path)
            return size, new_size, "optimized" if apply else "verified"
    except Exception as exc:
        return size, size, "skip-" + type(exc).__name__


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="Staged assets, e.g. _site/assets")
    parser.add_argument("--jobs", type=int, choices=(1, 2, 3, 4), default=2)
    parser.add_argument("--apply", action="store_true", help="Install verified smaller GIFs")
    args = parser.parse_args()
    if not args.directory.is_dir() or args.directory.is_symlink():
        parser.error("Expected a staged directory")
    executable = shutil.which("gifsicle")
    if not executable:
        print("Skipping GIFs because gifsicle is unavailable")
        return
    paths = sorted(p for p in args.directory.rglob("*") if p.suffix.lower() == ".gif")
    old = new = 0
    counts = Counter()
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = pool.map(lambda p: optimize(p, apply=args.apply, executable=executable), paths)
        for p, (a, b, status) in zip(paths, results):
            old += a
            new += b
            counts[status] += 1
            if status.startswith("skip-") and status != "skip-limit":
                print(status, p)
    print(json.dumps({"apply": args.apply, "gif_bytes_before": old, "gif_bytes_after": new,
                      "saved_bytes": old - new, "files": counts}, sort_keys=True))


if __name__ == "__main__":
    main()
