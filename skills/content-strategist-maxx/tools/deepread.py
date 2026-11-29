#!/usr/bin/env python3
"""deepread: take a pull of videos, pick the winners and losers, and read the winners closely.

For one sub-niche file made by smallwins.py --json-all it:
  1. labels winners and losers inside each channel-size tier (top and bottom third)
  2. counts title traits in both groups
  3. fetches, for the top winners: upload date, likes, chapters, the first 30
     seconds said, and the most liked comments (what viewers say they felt)
  4. writes a digest to read, and a contact sheet of thumbnails, winners beside losers

Usage:
  python deepread.py <pull.json> <out folder> [--top 10]

Needs yt-dlp. Reads public data only. No video is downloaded.
Created by <your brand>. Free to use, not for sale.
"""
import datetime
import html
import json
import os
import re
import statistics
import sys
import time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import teardown  # noqa: E402

JUNK = re.compile(r"official (music )?video|lyrics|full album|trailer|\bvevo\b|#shorts|live stream|podcast ep", re.I)
NEWSY = re.compile(r"\b(news|cnn|bbc|abc|nbc|cbs|fox|ted|tedx|bloomberg|cnbc|wsj|reuters|al jazeera|dw|sky)\b", re.I)


def tier(s):
    return "small" if s < 100_000 else "medium" if s < 1_000_000 else "big"


def clean(t):
    return teardown.clean(re.sub("[\U0001F300-\U0001FAFF☀-➿]", "", t or ""))


def facts(r):
    url = "https://www.youtube.com/watch?v=" + r["id"]
    raw, _ = teardown.ytdlp(["--dump-single-json", "--skip-download", "--no-playlist", "--write-comments",
                             "--extractor-args", "youtube:max_comments=25,all,0,0;comment_sort=top", url])
    out = dict(r)
    try:
        d = json.loads(raw)
    except ValueError:
        return out
    up = d.get("upload_date") or ""
    if len(up) == 8:
        age = (datetime.date.today() - datetime.date(int(up[:4]), int(up[4:6]), int(up[6:]))).days
        out["date"] = up[:4] + "-" + up[4:6] + "-" + up[6:]
        out["views_per_day"] = int(r["views"] / max(age, 1))
    out["likes_pct"] = round(100 * (d.get("like_count") or 0) / max(r["views"], 1), 2)
    out["chapters"] = [clean(c.get("title") or "") for c in (d.get("chapters") or [])][:14]
    cs = sorted(d.get("comments") or [], key=lambda c: -(c.get("like_count") or 0))[:5]
    out["comments"] = [(c.get("like_count") or 0, clean((c.get("text") or "")[:170])) for c in cs]
    time.sleep(1.0)
    lines, _ = teardown.transcript(url, limit=30)
    seen, said = set(), []
    for _, text in lines:
        text = clean(text)
        if text and text not in seen:
            seen.add(text)
            said.append(text)
    out["first30"] = " ".join(said)[:520]
    return out


def main():
    args = sys.argv[1:]
    if len(args) < 2:
        sys.exit(__doc__)
    top = 10
    if "--top" in args:
        k = args.index("--top")
        top = int(args[k + 1])
        del args[k:k + 2]
    src, out = args[0], args[1]
    name = os.path.splitext(os.path.basename(src))[0]
    os.makedirs(out, exist_ok=True)
    rows = [r for r in json.load(open(src, encoding="utf-8")) if r.get("subs", 0) > 0]
    before = len(rows)
    rows = [r for r in rows if not JUNK.search(r["title"]) and not NEWSY.search(r["channel"])]
    W, L = [], []
    for tn in ("small", "medium", "big"):
        g = sorted([r for r in rows if tier(r["subs"]) == tn], key=lambda r: r["ratio"])
        k = len(g) // 3
        for r in g[-k:] if k else []:
            r["tier"] = tn
            W.append(r)
        for r in g[:k]:
            r["tier"] = tn
            L.append(r)
    md = ["# " + name, "",
          "{} videos after dropping {} junk rows (music, trailers, news corporations). {} winners, {} losers, labelled inside each channel size.".format(
              len(rows), before - len(rows), len(W), len(L)), ""]
    if W and L:
        md.append("Median length: winners {} min, losers {} min. Median title: winners {} characters, losers {}.".format(
            int(statistics.median(r["duration"] for r in W) / 60), int(statistics.median(r["duration"] for r in L) / 60),
            int(statistics.median(len(r["title"]) for r in W)), int(statistics.median(len(r["title"]) for r in L))))
        md += ["", "| Title trait | Winners | Losers | Gap |", "|---|---|---|---|"]
        tab = []
        for label, pat in teardown.TRAITS:
            def has(t, pat=pat):
                return bool(re.search(r"\b[A-Z]{4,}\b", t)) if pat is None else bool(re.search(pat, t, re.I))
            w = 100 * sum(has(r["title"]) for r in W) / len(W)
            lo = 100 * sum(has(r["title"]) for r in L) / len(L)
            tab.append((w - lo, label, w, lo))
        for gap, label, w, lo in sorted(tab, reverse=True):
            md.append("| {} | {:.0f}% | {:.0f}% | {:+.0f} |".format(label, w, lo, gap))
        md.append("")

    # choose winners to read closely: best of each tier, small channels first
    pick = []
    for tn, n in (("small", top // 2 + 1), ("medium", top // 3 + 1), ("big", top // 5 + 1)):
        pick += sorted([r for r in W if r["tier"] == tn], key=lambda r: -r["ratio"])[:n]
    pick = pick[:top + 2]
    with ThreadPoolExecutor(3) as ex:
        deep = list(ex.map(facts, pick))
    json.dump({"winners": W, "losers": L, "deep": deep}, open(os.path.join(out, name + ".deep.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    md.append("## Winners read closely")
    for r in deep:
        md.append("")
        md.append("### {} ({}, {:,} subs)".format(clean(r["title"]), clean(r["channel"]), r["subs"]))
        md.append("- {}x subs | {:,} views | {} min | {} | {} views a day | likes {}%".format(
            r["ratio"], r["views"], r["duration"] // 60, r.get("date", "date unknown"),
            "{:,}".format(r["views_per_day"]) if "views_per_day" in r else "?", r.get("likes_pct", "?")))
        if r.get("first30"):
            md.append("- Opens: " + r["first30"])
        if r.get("chapters"):
            md.append("- Chapters: " + " / ".join(r["chapters"]))
        for likes, text in r.get("comments", []):
            md.append("- Comment [{}]: {}".format(likes, text))
    md += ["", "## Sample losers (same channel sizes)"]
    for r in sorted(L, key=lambda r: r["ratio"])[:10]:
        md.append("- {}x | {:,} views | {:,} subs | {} | {}".format(r["ratio"], r["views"], r["subs"], clean(r["channel"]), clean(r["title"])))
    open(os.path.join(out, name + ".digest.md"), "w", encoding="utf-8", newline="\n").write("\n".join(md) + "\n")

    def cells(sel):
        return "".join('<div><img src="https://i.ytimg.com/vi/{}/mqdefault.jpg"><p>{}x {}</p></div>'.format(
            r["id"], r["ratio"], html.escape(clean(r["title"])[:46])) for r in sel)
    w = sorted(W, key=lambda r: (r["tier"] != "small", -r["ratio"]))[:15]
    lo = sorted(L, key=lambda r: (r["tier"] != "small", r["ratio"]))[:15]
    open(os.path.join(out, name + ".sheet.html"), "w", encoding="utf-8").write(
        '<!doctype html><meta charset=utf-8><title>{0}</title><style>body{{margin:6px;font:10px/1.15 Arial;background:#fff}}'
        '.w{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}.g{{display:grid;grid-template-columns:repeat(3,1fr);gap:5px}}'
        'img{{width:100%;display:block}}p{{margin:1px 0 0;height:12px;overflow:hidden}}h2{{font-size:13px;margin:0 0 4px}}</style>'
        '<div class=w><div><h2>{0} WINNERS</h2><div class=g>{1}</div></div><div><h2>{0} LOSERS</h2><div class=g>{2}</div></div></div>'.format(
            html.escape(name), cells(w), cells(lo)))
    print(name, "rows", len(rows), "W", len(W), "L", len(L), "deep", len(deep))


if __name__ == "__main__":
    main()
