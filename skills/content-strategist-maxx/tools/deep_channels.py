#!/usr/bin/env python3
"""deep_channels: read the best videos of named channels closely.

Input is a JSON made by shorthooks.py --json (rows with channel, id, title,
views, x_median). For the top N videos of each channel it fetches the upload
date, chapters, first 30 seconds said and the most liked comments.

Usage: python deep_channels.py <shorthooks.json> <out.md> [--top 5]
Created by <your brand>. Free to use, not for sale.
"""
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deepread  # noqa: E402


def main():
    args = sys.argv[1:]
    if len(args) < 2:
        sys.exit(__doc__)
    top = 5
    if "--top" in args:
        k = args.index("--top")
        top = int(args[k + 1])
        del args[k:k + 2]
    rows = json.load(open(args[0], encoding="utf-8"))
    ch = {}
    for r in rows:
        ch.setdefault(r["channel"], []).append(r)
    pick = []
    for c, rs in ch.items():
        for r in rs[:top]:
            pick.append(dict(r, ratio=r["x_median"], subs=0, duration=0))
    with ThreadPoolExecutor(3) as ex:
        deep = list(ex.map(deepread.facts, pick))
    json.dump(deep, open(os.path.splitext(args[1])[0] + ".json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    md, cur = [], None
    for r in deep:
        if r["channel"] != cur:
            cur = r["channel"]
            md += ["", "## " + cur]
        md.append("")
        md.append("### " + deepread.clean(r["title"]))
        md.append("- {}x channel normal | {:,} views | {} | likes {}%".format(
            r["x_median"], r["views"], r.get("date", "date unknown"), r.get("likes_pct", "?")))
        if r.get("first30"):
            md.append("- Opens: " + r["first30"])
        if r.get("chapters"):
            md.append("- Chapters: " + " / ".join(r["chapters"]))
        for likes, text in r.get("comments", []):
            md.append("- Comment [{}]: {}".format(likes, text))
    open(args[1], "w", encoding="utf-8", newline="\n").write("\n".join(md) + "\n")
    print("read", len(deep), "videos from", len(ch), "channels")


if __name__ == "__main__":
    main()
