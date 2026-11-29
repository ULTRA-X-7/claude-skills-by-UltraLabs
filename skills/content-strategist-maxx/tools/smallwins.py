#!/usr/bin/env python3
"""smallwins: find videos from SMALL channels that got BIG views.

A video with far more views than its channel has subscribers did not win on
fame. It won on topic, format and packaging. Those are the ones to study.

Usage:
  python smallwins.py "davinci resolve tutorial" "ai tools" ...
  python smallwins.py --file queries.txt
Options:
  --per N        search results per query (default 40)
  --max-subs N   only channels at or under N subscribers (default 100000)
  --min-ratio X  views must be at least X times subscribers (default 5)
  --min-views N  ignore videos under N views (default 50000)
  --top N        rows to print (default 40)
  --shorts       look for Shorts (3 minutes or less) instead of long videos
  --json PATH    also save the winning rows as JSON
  --json-all PATH  save every video checked, any channel size, with subs and ratio

Needs yt-dlp:  python -m pip install yt-dlp
Reads public data only. Counts are rounded by YouTube.
Created by <your brand>. Free to use, not for sale.
"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor


def run(cmd):
    try:
        return subprocess.run([sys.executable, "-m", "yt_dlp"] + cmd, capture_output=True,
                              text=True, encoding="utf-8", errors="replace", timeout=180).stdout
    except subprocess.TimeoutExpired:
        return ""


SHORTS = False


def search(query, per):
    q = query + " #shorts" if SHORTS else query
    out = run(["--flat-playlist", "--dump-json", f"ytsearch{per}:{q}"])
    rows = []
    for line in out.splitlines():
        try:
            d = json.loads(line)
        except ValueError:
            continue
        dur = d.get("duration") or 0
        if d.get("view_count") and d.get("channel_id") and ((0 < dur <= 180) if SHORTS else dur >= 90):
            rows.append({"title": d.get("title", ""), "views": int(d["view_count"]),
                         "channel": d.get("channel") or d.get("uploader") or "",
                         "channel_id": d["channel_id"], "id": d.get("id", ""),
                         "duration": int(d.get("duration") or 0), "query": query})
    return rows


def subs(channel_id):
    """Subscriber count for a channel. 0 when YouTube gives nothing back."""
    for _ in range(2):
        out = run(["--flat-playlist", "--playlist-items", "1", "--dump-single-json",
                   f"https://www.youtube.com/channel/{channel_id}/videos"])
        try:
            data = json.loads(out)
            if isinstance(data, dict) and data.get("channel_follower_count"):
                return channel_id, int(data["channel_follower_count"])
        except (ValueError, TypeError):
            pass
    return channel_id, 0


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

    per = opt("--per", 40, int)
    max_subs = opt("--max-subs", 100000, int)
    min_ratio = opt("--min-ratio", 5.0, float)
    min_views = opt("--min-views", 50000, int)
    top = opt("--top", 40, int)
    jpath = opt("--json", None)
    jall = opt("--json-all", None)
    qfile = opt("--file", None)
    global SHORTS
    if "--shorts" in args:
        args.remove("--shorts")
        SHORTS = True
    queries = list(args)
    if qfile:
        with open(qfile, encoding="utf-8") as f:
            queries += [ln.strip() for ln in f if ln.strip() and not ln.startswith("#")]
    if not queries:
        sys.exit("Give at least one search query.")

    with ThreadPoolExecutor(4) as ex:
        found = [r for rows in ex.map(lambda q: search(q, per), queries) for r in rows]
    seen, vids = set(), []
    for r in found:
        if r["id"] not in seen and r["views"] >= min_views:
            seen.add(r["id"])
            vids.append(r)
    ids = sorted({r["channel_id"] for r in vids})
    with ThreadPoolExecutor(8) as ex:
        sub_map = dict(ex.map(subs, ids))

    if jall:
        allrows = []
        for r in vids:
            sc = sub_map.get(r["channel_id"], 0)
            if sc > 0:
                allrows.append(dict(r, subs=sc, ratio=round(r["views"] / sc, 2)))
        with open(jall, "w", encoding="utf-8") as f:
            json.dump(allrows, f, ensure_ascii=False, indent=1)

    hits = []
    for r in vids:
        s = sub_map.get(r["channel_id"], 0)
        if 0 < s <= max_subs and r["views"] / s >= min_ratio:
            r["subs"] = s
            r["ratio"] = round(r["views"] / s, 1)
            hits.append(r)
    hits.sort(key=lambda r: -r["ratio"])

    sys.stdout.reconfigure(encoding="utf-8")
    print(f"{len(queries)} queries, {len(vids)} videos checked, {len(ids)} channels, {len(hits)} small-channel wins")
    print("| x subs | Views | Subs | Min | Channel | Title | Query |")
    print("|---|---|---|---|---|---|---|")
    for r in hits[:top]:
        t = r["title"].replace("|", "/")
        print(f"| {r['ratio']}x | {r['views']:,} | {r['subs']:,} | {r['duration'] // 60} | "
              f"{r['channel'].replace('|', '/')} | {t} | {r['query']} |")
    if jpath:
        with open(jpath, "w", encoding="utf-8") as f:
            json.dump(hits, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
