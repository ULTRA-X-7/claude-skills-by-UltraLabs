#!/usr/bin/env python3
"""build_thumb_md: turn the hand-made thumbnail tags into library/thumbnails.md.

Reads data/deep/thumb_tags_*.json (newest) and the deepread files, and writes a
library of real winning thumbnails: what each shows, its words, its kind, its score.

Usage: python build_thumb_md.py
Created by <your brand>. Free to use, not for sale.
"""
import glob
import json
import os
import re
import statistics

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R)
tags = json.load(open(sorted(glob.glob("data/deep/thumb_tags_*.json"))[-1], encoding="utf-8"))
note = tags.pop("_note", "")
NAMES = {"ai-versus": "AI versus AI", "ai-news": "AI news", "ai-launches": "New model launches",
         "ai-prompting": "Prompting", "gaming-gta": "GTA gameplay", "infotainment-small": "Infotainment, small channels"}


def clean(t):
    t = re.sub("[\U0001F300-\U0001FAFF☀-➿]", "", t or "")
    for a, b in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'), ("–", "-"),
                 ("—", "-"), ("…", "..."), ("|", "/")):
        t = t.replace(a, b)
    return re.sub(r"\s+", " ", t).strip()


rows, parts = [], []
for niche, items in tags.items():
    d = json.load(open("data/deep/" + niche + ".deep.json", encoding="utf-8"))
    W = sorted(d["winners"], key=lambda r: (r.get("tier") != "small", -r["ratio"]))
    lines = ["## " + NAMES.get(niche, niche), "",
             "| Score | Views | Subs | Kind | What it shows | Words on it | Face | Title |", "|---|---|---|---|---|---|---|---|"]
    for n, (kind, shows, words, face) in sorted(items.items(), key=lambda kv: int(kv[0])):
        r = W[int(n) - 1]
        wc = 0 if words.lower().startswith("no text") else len(re.findall(r"[A-Za-z0-9$%#*']+", words))
        rows.append({"niche": niche, "kind": kind, "face": face, "wc": wc, "ratio": r["ratio"]})
        lines.append("| {}x | {:,} | {:,} | {} | {} | {} | {} | [{}](https://www.youtube.com/watch?v={}) |".format(
            r["ratio"], r["views"], r["subs"], kind, shows, words, face, clean(r["title"])[:70], r["id"]))
    parts.append("\n".join(lines))

n = len(rows)
kinds = {}
for r in rows:
    kinds[r["kind"]] = kinds.get(r["kind"], 0) + 1
noface = sum(1 for r in rows if r["face"] == "none")
real = sum(1 for r in rows if r["face"].startswith("real"))
notext = sum(1 for r in rows if r["wc"] == 0)
wcs = [r["wc"] for r in rows if r["wc"]]
kind_line = ", ".join("{} {}".format(k, v) for k, v in sorted(kinds.items(), key=lambda kv: -kv[1]))
by = {}
for r in rows:
    by.setdefault(r["niche"], []).append(r)
niche_lines = "\n".join("| {} | {} | {} | {} | {} |".format(
    NAMES.get(k, k), len(v), sum(1 for r in v if r["face"] == "none"),
    sum(1 for r in v if r["face"].startswith("real")),
    ", ".join("{} {}".format(a, b) for a, b in sorted(
        {x: sum(1 for r in v if r["kind"] == x) for x in {r["kind"] for r in v}}.items(), key=lambda kv: -kv[1])))
    for k, v in by.items())

doc = """# Thumbnail library: real winners, tagged

{n} winning thumbnails from six sub-niches, each looked at and tagged by hand on 2026-11-17. Winners are videos in the top third by views per subscriber inside their channel size, small channels listed first. Click a title to see the video and its thumbnail. All of them can be seen together in `thumbnail-library.html`.

Kinds are Aprilynne Alter's five: moment, story, result, transformation, novelty.

Never copy a thumbnail. Take the kind and the layout, and make it with the user's own subject.

## The counts

- Kinds: {kinds}.
- No face at all: {noface} of {n}. A real person's face: {real} of {n}. The rest are game or drawn characters.
- No words: {notext} of {n}. Where there are words, the middle count is {med}, and most have {lo} to {hi}.

| Sub-niche | Tagged | No face | Real face | Kinds |
|---|---|---|---|---|
{niche_lines}

## Layouts that repeat among winners

Each of these shows up three or more times in the rows below.

1. The split. Two or more panels, one per AI or per version, each showing its own result, with a name or logo on each. 9 of the 12 AI versus winners and 3 launch winners. It is the standard for "which one is better" and it works because the picture already holds the contest.
2. The ladder. The same scene repeated across panels with a label on each: Low to Ultracode, Unity to Unreal. The viewer reads left to right and wants to see the last panel.
3. The curve with a marker. One chart line and a point on it: "WE'RE HERE", "After The Burst", "old way". Four winners across three sub-niches. A chart tells a story in one glance, and it costs nothing to make.
4. The red circle and a rarity number. "0.001%" with a circle on the key detail, twice in GTA.
5. One object, drawn or cut open. A chip like a city, the Earth in cross-section, robots in a crowd. No face needed.
6. Presenter plus words about the viewer. "YOU'RE USING AI WRONG", "THIS WORKS". Only in prompting, where every winner but two has a real face.
7. The plain truth. A raw screenshot of the app, or a real photo with no design. Rare, and it stands out because nothing else looks like it.

## What this adds to the rules

- In AI versus, news and launches, most winners have no real face. The user does not need to be on his thumbnails there.
- In prompting and tutorials, a real face is on nearly every winner, and on nearly every loser too. It is the uniform of that niche, not an edge.
- Words are short and they are not the title. They are a label per panel, a verdict, or a line from the story.
- The curve, the split and the ladder are all things a motion designer builds fast and cleanly.

## Limits

- {n} thumbnails, tagged by one reader by eye. Another reader could call a few differently.
- Winners only. The losers were viewed earlier and are described in each playbook, but not tagged one by one.
- Three tutorial sub-niches and two gaming ones were viewed and not itemized, because their winners and losers look alike or were covered in `playbooks/gaming.md`.
- A kind is a judgment. Several thumbnails are two kinds at once.

{parts}
""".format(n=n, kinds=kind_line, noface=noface, real=real, notext=notext,
           med=int(statistics.median(wcs)), lo=sorted(wcs)[len(wcs) // 5], hi=sorted(wcs)[-len(wcs) // 5 - 1],
           niche_lines=niche_lines, parts="\n\n".join(parts))
open("library/thumbnails.md", "w", encoding="utf-8", newline="\n").write(doc)
print("wrote library/thumbnails.md:", n, "thumbnails |", kind_line, "| no face", noface, "| real", real, "| no text", notext)
