#!/usr/bin/env python3
"""outliers: list a YouTube channel's titles ranked by views against the channel median.

A title that got 5x the channel's normal views is real proof a frame works.

Usage:
  python outliers.py https://www.youtube.com/@CHANNEL            (top 25 of last 200)
  python outliers.py https://www.youtube.com/@CHANNEL --last 400 --top 50
  python outliers.py URL --shorts                                 (Shorts tab)
  python outliers.py --from-json saved.json                       (offline, for tests)

Needs yt-dlp once:  python -m pip install yt-dlp
Reads public data only. Nothing is downloaded except the list of titles and view counts.
Created by <your brand>. Free to use, not for sale.
"""
import json
import statistics
import subprocess
import sys


def fetch(url, last, shorts):
    tab = "/shorts" if shorts else "/videos"
    if not url.rstrip("/").endswith(("/videos", "/shorts")):
        url = url.rstrip("/") + tab
    cmd = [sys.executable, "-m", "yt_dlp", "--flat-playlist", "--dump-json",
           "--playlist-end", str(last), url]
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                             check=True).stdout
    except subprocess.CalledProcessError as e:
        if "No module named yt_dlp" in (e.stderr or ""):
            sys.exit("yt-dlp is missing. Run: python -m pip install yt-dlp")
        sys.exit("yt-dlp failed: " + (e.stderr or "").strip()[-300:])
    return [json.loads(line) for line in out.splitlines() if line.strip()]


def rank(rows, top):
    vids = [(r.get("title") or "", int(r.get("view_count") or 0)) for r in rows]
    vids = [v for v in vids if v[1] > 0 and v[0]]
    if len(vids) < 5:
        sys.exit("Fewer than 5 videos with view counts. Nothing to compare.")
    median = statistics.median(v[1] for v in vids)
    scored = sorted(((views / median, views, title) for title, views in vids), reverse=True)
    return median, len(vids), scored[:top]


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        sys.exit(__doc__)

    def opt(name, default):
        if name in args:
            k = args.index(name)
            val = args[k + 1]
            del args[k:k + 2]
            return val
        return default

    last = int(opt("--last", 200))
    top = int(opt("--top", 25))
    src = opt("--from-json", None)
    shorts = "--shorts" in args
    if shorts:
        args.remove("--shorts")
    if src:
        with open(src, encoding="utf-8") as f:
            rows = json.load(f)
    else:
        rows = fetch(args[0], last, shorts)
    median, n, scored = rank(rows, top)
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"{n} videos, median {int(median):,} views")
    print("| x median | Views | Title |")
    print("|---|---|---|")
    for score, views, title in scored:
        print(f"| {score:.1f}x | {views:,} | {title.replace('|', '/')} |")


if __name__ == "__main__":
    main()
