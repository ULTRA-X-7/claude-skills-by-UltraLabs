"""Script and hook facts from YouTube json3 auto-captions, for each Short in top/ and low/.
Per Short: duration, words, words per minute, first 3 s and 8 s words, first line,
last line, time to first word, whether the last line loops back into the first.
Writes script.json and prints a table.
Usage: python -I script_an.py
"""
import json, glob, os, re, statistics as st

def words_from(j3):
    out = []
    for ev in j3.get("events", []):
        t0 = ev.get("tStartMs", 0)
        for s in ev.get("segs", []) or []:
            w = s.get("utf8", "").strip()
            if not w or w == "\n":
                continue
            t = (t0 + s.get("tOffsetMs", 0)) / 1000
            for part in w.split():
                out.append((t, part))
    return out

rows = []
for g in ("top", "low"):
    for info in sorted(glob.glob(f"{g}/*.info.json")):
        vid = os.path.basename(info).split(".")[0]
        m = json.load(open(info, encoding="utf8"))
        subs = glob.glob(f"{g}/{vid}.en*.json3")
        W = words_from(json.load(open(subs[0], encoding="utf8"))) if subs else []
        dur = m.get("duration") or 0
        text = " ".join(w for _, w in W)
        sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
        first3 = " ".join(w for t, w in W if t < 3)
        first8 = " ".join(w for t, w in W if t < 8)
        rows.append({
            "group": g, "id": vid, "views": m.get("view_count"), "likes": m.get("like_count"),
            "comments": m.get("comment_count"), "title": m.get("title"), "duration": dur,
            "upload": m.get("upload_date"), "words": len(W),
            "wpm": round(len(W) / dur * 60) if dur and W else None,
            "t_first_word": round(W[0][0], 2) if W else None,
            "first3": first3, "first8": first8,
            "last": " ".join(w for _, w in W[-14:]),
            "has_subs": bool(subs),
        })

json.dump(rows, open("script.json", "w", encoding="utf8"), indent=1, ensure_ascii=False)
for g in ("top", "low"):
    R = [r for r in rows if r["group"] == g and r["has_subs"]]
    if not R:
        continue
    print(f"\n== {g}: {len(R)} with captions")
    for k in ("duration", "words", "wpm", "t_first_word"):
        v = [r[k] for r in R if r[k] is not None]
        print(f"  {k:13} median {st.median(v)}  range {min(v)} to {max(v)}")
    lk = [r["likes"] / r["views"] * 100 for r in R if r["likes"] and r["views"]]
    cm = [r["comments"] / r["views"] * 1000 for r in R if r["comments"] and r["views"]]
    if lk: print(f"  likes per 100 views median {st.median(lk):.2f}   comments per 1000 views {st.median(cm):.2f}")
    years = [r["upload"][:4] for r in R if r["upload"]]
    print("  upload years", {y: years.count(y) for y in sorted(set(years))})
