#!/usr/bin/env python3
"""shorthooks: the first words of a channel's best Shorts.

For each channel it finds the Shorts that beat the channel's own normal, then
reads the captions and prints what is said in the first 3 and first 8 seconds.
Real hooks from real winners.

Usage:
  python shorthooks.py https://www.youtube.com/@CHANNEL [more channels]
Options:
  --top N     Shorts per channel (default 8)
  --last N    how far back to look (default 150)
  --long      read long videos instead of Shorts
  --json PATH save rows as JSON

Needs yt-dlp:  python -m pip install yt-dlp
Reads public data only. Captions are fetched as text. No video is downloaded.
Created by <your brand>. Free to use, not for sale.
"""
import glob
import json
import os
import re
import statistics
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor


def ytdlp(args, timeout=150):
    try:
        return subprocess.run([sys.executable, "-m", "yt_dlp"] + args, capture_output=True,
                              text=True, encoding="utf-8", errors="replace", timeout=timeout).stdout
    except subprocess.TimeoutExpired:
        return ""


def clean(t):
    for a, b in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'),
                 ("–", "-"), ("—", "-"), ("…", "..."), ("|", "/")):
        t = t.replace(a, b)
    t = re.sub(r"\[[^\]]*\]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def top_videos(url, last, top, tab):
    out = ytdlp(["--flat-playlist", "--dump-json", "--playlist-end", str(last), url.rstrip("/") + tab])
    vids = []
    for line in out.splitlines():
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get("view_count") and d.get("id"):
            vids.append((int(d["view_count"]), d["id"], d.get("title") or ""))
    if len(vids) < 5:
        return 0, []
    med = statistics.median(v[0] for v in vids)
    return med, sorted(vids, reverse=True)[:top]


def first_words(video_id):
    """Words spoken up to 3s and up to 8s, using word timings when captions have them."""
    with tempfile.TemporaryDirectory() as d:
        ytdlp(["--skip-download", "--write-auto-subs", "--write-subs", "--sub-langs", "en,en-orig,hi,hi-orig",
               "--sub-format", "json3", "-o", os.path.join(d, "s"),
               "https://www.youtube.com/watch?v=" + video_id], timeout=90)
        files = sorted(glob.glob(os.path.join(d, "*.json3")))
        if not files:
            return "", "", ""
        pick = [f for f in files if ".en" in os.path.basename(f)] or files
        try:
            data = json.load(open(pick[0], encoding="utf-8"))
        except ValueError:
            return "", "", ""
    words = []
    for ev in data.get("events", []):
        base = ev.get("tStartMs", 0)
        for seg in ev.get("segs", []) or []:
            w = seg.get("utf8", "").replace(chr(10), " ")
            if w:
                words.append(((base + seg.get("tOffsetMs", 0)) / 1000, w if w.strip() else " "))
    a = clean("".join(w for t, w in words if t <= 3.0))
    b = clean("".join(w for t, w in words if t <= 8.0))
    c = clean("".join(w for t, w in words if t <= 20.0))
    return a, b, c


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        sys.exit(__doc__)

    def opt(name, default, cast=str):
        if name in args:
            k = args.index(name)
            val = cast(args[k + 1])
            del args[k:k + 2]
            return val
        return default

    top = opt("--top", 8, int)
    last = opt("--last", 150, int)
    jpath = opt("--json", None)
    tab = "/shorts"
    if "--long" in args:
        args.remove("--long")
        tab = "/videos"
    sys.stdout.reconfigure(encoding="utf-8")
    rows = []
    for url in args:
        name = url.rstrip("/").split("@")[-1]
        med, vids = top_videos(url, last, top, tab)
        if not vids:
            print("## {}\nNo data (no such tab, or too few videos).\n".format(name))
            continue
        with ThreadPoolExecutor(6) as ex:
            hooks = list(ex.map(lambda v: first_words(v[1]), vids))
        print("## {} (median {:,} views)".format(name, int(med)))
        for (views, vid, title), (h3, h8, h20) in zip(vids, hooks):
            print("- {:.1f}x | {:,} | {}".format(views / med, views, clean(title)))
            print("  - 0-3s: {}".format(h3 or "(no speech or no captions)"))
            print("  - 0-8s: {}".format(h8 or "(none)"))
            rows.append({"channel": name, "id": vid, "title": title, "views": views,
                         "x_median": round(views / med, 1), "h3": h3, "h8": h8, "h20": h20})
        print()
    if jpath:
        with open(jpath, "w", encoding="utf-8") as f:
            json.dump(rows, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
