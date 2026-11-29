#!/usr/bin/env python3
"""openings: read the first 30 seconds said in the winning videos of each sub-niche.

Takes deepread result files, picks the top winners in each, and reads their
captions. Saves one JSON with title, score, the first 10 seconds and the first
30 seconds of speech. Also builds numbered thumbnail sheets of the same winners.

Usage: python openings.py <out.json> <sheet folder> [--each 20] data/deep/a.deep.json ...
Created by <your brand>. Free to use, not for sale.
"""
import html
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import teardown  # noqa: E402
import deepread  # noqa: E402


def read(r):
    lines, _ = teardown.transcript("https://www.youtube.com/watch?v=" + r["id"], limit=30)
    seen, t10, t30 = set(), [], []
    for start, text in lines:
        text = deepread.clean(text)
        if not text or text in seen:
            continue
        seen.add(text)
        t30.append(text)
        if start <= 10:
            t10.append(text)
    time.sleep(0.6)
    return dict(r, open10=" ".join(t10), open30=" ".join(t30)[:700])


def main():
    args = sys.argv[1:]
    if len(args) < 3:
        sys.exit(__doc__)
    each = 20
    if "--each" in args:
        k = args.index("--each")
        each = int(args[k + 1])
        del args[k:k + 2]
    out, sheets = args[0], args[1]
    os.makedirs(sheets, exist_ok=True)
    jobs = []
    for p in args[2:]:
        d = json.load(open(p, encoding="utf-8"))
        niche = os.path.basename(p).split(".")[0]
        W = sorted(d["winners"], key=lambda r: (r.get("tier") != "small", -r["ratio"]))[:each]
        for i, r in enumerate(W):
            jobs.append({"niche": niche, "n": i + 1, "id": r["id"], "title": r["title"], "channel": r["channel"],
                         "views": r["views"], "subs": r["subs"], "ratio": r["ratio"], "tier": r.get("tier", ""),
                         "duration": r.get("duration", 0)})
        # numbered sheets, 12 per page
        for page in range(0, min(len(W), 24), 12):
            cells = "".join(
                '<div><img src="https://i.ytimg.com/vi/{}/mqdefault.jpg"><p><b>{}</b> {}x {}</p></div>'.format(
                    r["id"], page + i + 1, r["ratio"], html.escape(deepread.clean(r["title"])[:44]))
                for i, r in enumerate(W[page:page + 12]))
            open(os.path.join(sheets, "{}-{}.html".format(niche, page // 12 + 1)), "w", encoding="utf-8").write(
                '<!doctype html><meta charset=utf-8><title>{0}</title><style>body{{margin:6px;font:12px/1.2 Arial;background:#fff}}'
                '.g{{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}}img{{width:100%;display:block}}'
                'p{{margin:2px 0 0;height:15px;overflow:hidden}}h2{{font-size:14px;margin:0 0 5px}}</style>'
                '<h2>{0} winners, page {1}</h2><div class=g>{2}</div>'.format(html.escape(niche), page // 12 + 1, cells))
    with ThreadPoolExecutor(3) as ex:
        res = list(ex.map(read, jobs))
    json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    ok = sum(1 for r in res if r["open30"])
    print("read", ok, "of", len(res), "openings")


if __name__ == "__main__":
    main()
