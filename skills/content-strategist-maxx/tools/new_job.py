#!/usr/bin/env python3
"""new_job: start a production job folder with its shared job file.

Makes <base>/<slug>/ with JOB.md (one section per stage and role, a decision
log and a gate table), plus assets/, refs/, work/ and deliver/ folders.
Every agent reads all of JOB.md and writes only its own section.

Usage: python new_job.py "<job name>" [--base <folder>] [--type reel|video|launch|carousel]
Default base: ~/Videos/content-jobs
Created by <your brand>. Free to use, not for sale.
"""
import datetime
import os
import re
import sys

TEMPLATE = """# JOB: {name}

Type: {type}. Opened {date}. Producer: main session. Rules: `rules/production.md`.

## Gates

| Gate | What the user approves | Status | Date |
|---|---|---|---|
| G1 | the concept and named style | open | |
| G2 | the script | open | |
| G3 | the look (style frames) and the timing (animatic) | open | |
| G4 | the final delivery | open | |

## 0. Brief (producer)

1. Who is it for (one real person):
2. The one idea:
3. Where it goes (platform, size, length):
4. What they feel or do after:
5. Raw material (real facts, numbers, footage, links):
6. Brand (the user's brand or client; logo, colors, fonts):
7. Voice (the user records, or AI voice, which language):
8. Music (catalog, Gemini prompt, none):
9. References the user likes, and what exactly he likes:

## 1. Strategy (content-strategist)

## 2. Concepts (creative-director)

Safe:
Bold:
Wild:
Pick and why:
The user's choice (G1):

## 3. Script and package (writer, packaging)

### Script (timed)

### Title, hook, cover

### Editor gate (story-editor)

## 4. Look and animatic (graphic-designer, motion, sound-designer)

### Named style and recipe

### Style frames (paths)

### Animatic and pacing targets

### Sound sheet

## 5. Production (motion, sound)

### Assets and credits

### Build notes

## 6. QC (story-editor, creative-director)

| Check | Result |
|---|---|
| slopcheck | |
| facts | |
| designcheck | |
| framework check | |
| pacing vs benchmarks | |
| loudness | |
| safe zones | |
| scorecard | |

### Creative director review

## 7. Delivery (producer)

Files in `deliver/`:

## 8. Learn (story-growth, producer)

The user's reactions (to feedback skill):
Numbers at 7 days:

## Decision log

| Date | Stage | Decision | Owner | Why |
|---|---|---|---|---|
"""


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    base, kind = "~/Videos/content-jobs", "video"
    if "--base" in a:
        k = a.index("--base")
        base = a[k + 1]
        del a[k:k + 2]
    if "--type" in a:
        k = a.index("--type")
        kind = a[k + 1]
        del a[k:k + 2]
    name = " ".join(a)
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    root = os.path.join(base, slug)
    if os.path.exists(os.path.join(root, "JOB.md")):
        sys.exit("job already exists: " + root)
    for d in ("assets", "refs", "work", "deliver"):
        os.makedirs(os.path.join(root, d), exist_ok=True)
    open(os.path.join(root, "JOB.md"), "w", encoding="utf-8", newline="\n").write(
        TEMPLATE.format(name=name, type=kind, date=datetime.date.today().isoformat()))
    print("job ready:", root)


if __name__ == "__main__":
    main()
