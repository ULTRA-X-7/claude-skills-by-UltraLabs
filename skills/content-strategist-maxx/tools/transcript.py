#!/usr/bin/env python3
"""transcript: save what is said in a YouTube video, and pull out the rule-like parts.

Usage:
  python transcript.py <url or id> --out talk.txt        full transcript with times
  python transcript.py <url or id> --digest 40           the 40 passages most likely to hold advice
  python transcript.py <url or id> --digest 40 --words title,thumbnail,hook
                                                          score passages on your own words too

A long interview is too much to read in one go. The digest cuts it into
passages of about 45 seconds and ranks them by how many advice words they hold
(title, thumbnail, hook, retention, click, idea, format, always, never, mistake,
first, rule, numbers). It is a reading aid. The quotes are the speaker's own
words as YouTube's captions heard them, so check a line before quoting it.

Needs yt-dlp:  python -m pip install yt-dlp
Created by <your brand>. Free to use, not for sale.
"""
import glob
import json
import os
import re
import subprocess
import sys
import tempfile

BASE = ("title thumbnail hook retention click idea format always never mistake first rule "
        "audience viewer curiosity packaging intro story stakes payoff test data outlier "
        "views watch promise expect pattern framework principle secret biggest important "
        "shorts niche series consistent because why").split()


def fetch(url):
    if not url.startswith("http"):
        url = "https://www.youtube.com/watch?v=" + url
    with tempfile.TemporaryDirectory() as d:
        subprocess.run([sys.executable, "-m", "yt_dlp", "--skip-download", "--write-auto-subs",
                        "--write-subs", "--sub-langs", "en,en-orig", "--sub-format", "json3",
                        "-o", os.path.join(d, "s"), url], capture_output=True, timeout=180)
        files = sorted(glob.glob(os.path.join(d, "*.json3")))
        if not files:
            return []
        pick = [f for f in files if ".en." in os.path.basename(f) or f.endswith(".en.json3")] or files
        data = json.load(open(pick[0], encoding="utf-8"))
    out = []
    for ev in data.get("events", []):
        text = "".join(s.get("utf8", "") for s in ev.get("segs", []) or []).replace(chr(10), " ").strip()
        if text:
            out.append((ev.get("tStartMs", 0) / 1000, text))
    return out


def passages(lines, span=45):
    blocks, cur, start = [], [], None
    for t, text in lines:
        if start is None:
            start = t
        if cur and cur[-1] == text:
            continue
        cur.append(text)
        if t - start >= span:
            blocks.append((start, re.sub(r"\s+", " ", " ".join(cur)).strip()))
            cur, start = [], None
    if cur:
        blocks.append((start or 0, re.sub(r"\s+", " ", " ".join(cur)).strip()))
    return blocks


def stamp(t):
    t = int(t)
    return "{}:{:02d}:{:02d}".format(t // 3600, t % 3600 // 60, t % 60) if t >= 3600 else "{}:{:02d}".format(t // 60, t % 60)


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        sys.exit(__doc__)

    def opt(name, default=None):
        if name in args:
            k = args.index(name)
            val = args[k + 1]
            del args[k:k + 2]
            return val
        return default

    out = opt("--out")
    digest = opt("--digest")
    extra = opt("--words", "")
    lines = fetch(args[0])
    sys.stdout.reconfigure(encoding="utf-8")
    if not lines:
        sys.exit("No captions could be read for this video.")
    blocks = passages(lines)
    if out:
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            for t, text in blocks:
                f.write("[{}] {}\n\n".format(stamp(t), text))
        print("saved", out, "-", len(blocks), "passages,", sum(len(b[1].split()) for b in blocks), "words")
    if digest:
        words = BASE + [w.strip().lower() for w in extra.split(",") if w.strip()]
        scored = []
        for t, text in blocks:
            low = text.lower()
            s = sum(low.count(w) for w in words) + 2 * len(re.findall(r"\b\d+(?:\.\d+)?%?", low))
            s += 3 * sum(low.count(w) for w in ("the reason", "the key", "what i", "we found", "we tested",
                                                 "the mistake", "the rule", "number one", "most people"))
            scored.append((s / max(len(text.split()), 40) * 100, t, text))
        top = sorted(scored, reverse=True)[:int(digest)]
        for s, t, text in sorted(top, key=lambda x: x[1]):
            print("[{}] {}\n".format(stamp(t), text))


if __name__ == "__main__":
    main()
