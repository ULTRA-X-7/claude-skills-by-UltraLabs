#!/usr/bin/env python3
"""teardown: pull the facts needed to work out why one video got its views.

Give it a link. It reports the numbers, the title's traits, the first minute of
what is said, and where the video sits against its own channel.

Usage:
  python teardown.py <video url>
  python teardown.py <video url> --comments      also the 15 most liked comments (slower)
  python teardown.py <video url> --out report.md  save the report

Works on YouTube videos and Shorts. Instagram Reels and other sites give fewer
facts and often need you to be signed in, so the report says what is missing.

Needs yt-dlp:  python -m pip install yt-dlp
Reads public data only. No video is downloaded. Captions are fetched as text.
Created by <your brand>. Free to use, not for sale.
"""
import datetime
import glob
import json
import os
import re
import statistics
import subprocess
import sys
import tempfile


def ytdlp(args, timeout=240):
    try:
        p = subprocess.run([sys.executable, "-m", "yt_dlp"] + args, capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=timeout)
        return p.stdout, p.stderr
    except subprocess.TimeoutExpired:
        return "", "timed out"


def clean(t):
    for a, b in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'),
                 ("–", "-"), ("—", "-"), ("…", "..."), ("|", "/")):
        t = t.replace(a, b)
    return re.sub(r"\s+", " ", t).strip()


TRAITS = [
    ("sells an idea with Explained / Every / Entire / History of", r"\b(explained|every|entire|history of|what happened to)\b"),
    ("states a length of time", r"\b\d+\s?(min|mins|minutes|hours?|hrs?|seconds?|days?)\b"),
    ("first person (I / My / We)", r"^(i|my|we)\b"),
    ("names a tool or brand", r"chatgpt|claude|gemini|gpt|openai|n8n|cursor|windows|nvidia|notebooklm|copilot|roblox|minecraft"),
    ("tutorial words (tutorial, course, guide, beginner)", r"beginner|tutorial|course|guide|masterclass"),
    ("a number", r"\d"),
    ("a question", r"\?"),
    ("a versus", r"\bvs\.?\b"),
    ("a negative or dark word", r"fail|worst|dead|died|trap|wrong|problem|never|stop|destroy|kill|broke|disturbing|dark|scar"),
    ("brackets", r"[(\[]"),
    ("a word in ALL CAPS", None),
    ("pipes or hashtags", r"[|#]"),
]


def title_traits(title):
    hits = []
    for label, pat in TRAITS:
        if pat is None:
            if re.search(r"\b[A-Z]{4,}\b", title):
                hits.append(label)
        elif re.search(pat, title, re.I):
            hits.append(label)
    return hits


def transcript(url, limit=75):
    """First `limit` seconds of captions as (start, text) pairs. Empty if none."""
    with tempfile.TemporaryDirectory() as d:
        ytdlp(["--skip-download", "--write-auto-subs", "--write-subs", "--sub-langs", "en,en-orig,hi,hi-orig",
               "--sub-format", "json3", "-o", os.path.join(d, "s"), url], timeout=120)
        files = sorted(glob.glob(os.path.join(d, "*.json3")))
        if not files:
            return [], ""
        pick = [f for f in files if ".en" in os.path.basename(f)] or files
        try:
            data = json.load(open(pick[0], encoding="utf-8"))
        except ValueError:
            return [], ""
        lang = os.path.basename(pick[0]).split(".")[-2]
        lines, total = [], 0
        for ev in data.get("events", []):
            start = ev.get("tStartMs", 0) / 1000
            text = "".join(s.get("utf8", "") for s in ev.get("segs", []) or []).replace("\n", " ").strip()
            if not text:
                continue
            total += len(text.split())
            if start <= limit:
                lines.append((start, text))
        return lines, lang + ("|" + str(total))


def channel_median(channel_url, n=60):
    out, _ = ytdlp(["--flat-playlist", "--dump-json", "--playlist-end", str(n),
                    channel_url.rstrip("/") + "/videos"])
    views = []
    for line in out.splitlines():
        try:
            v = json.loads(line).get("view_count")
        except ValueError:
            continue
        if v:
            views.append(int(v))
    return (statistics.median(views), len(views)) if len(views) >= 5 else (0, len(views))


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        sys.exit(__doc__)
    want_comments = "--comments" in args
    if want_comments:
        args.remove("--comments")
    out_path = None
    if "--out" in args:
        k = args.index("--out")
        out_path = args[k + 1]
        del args[k:k + 2]
    url = args[0]

    cmd = ["--dump-single-json", "--skip-download", "--no-playlist"]
    if want_comments:
        cmd += ["--write-comments", "--extractor-args", "youtube:max_comments=40,all,0,0;comment_sort=top"]
    raw, err = ytdlp(cmd + [url])
    try:
        d = json.loads(raw)
    except ValueError:
        sys.exit("Could not read this link. yt-dlp said: " + err.strip()[-300:])

    title = clean(d.get("title") or "")
    views = d.get("view_count") or 0
    likes = d.get("like_count")
    comments = d.get("comment_count")
    subs = d.get("channel_follower_count") or 0
    dur = d.get("duration") or 0
    up = d.get("upload_date") or ""
    age = None
    if len(up) == 8:
        age = (datetime.date.today() - datetime.date(int(up[:4]), int(up[4:6]), int(up[6:]))).days
    R = []
    R.append("# Teardown: " + title)
    R.append("")
    R.append("Link: " + (d.get("webpage_url") or url))
    R.append("Channel: {} ({} subscribers)".format(clean(d.get("channel") or d.get("uploader") or "?"),
                                                   "{:,}".format(subs) if subs else "unknown"))
    R.append("")
    R.append("## Numbers")
    R.append("- Views: {:,}".format(views))
    if subs:
        R.append("- Views per subscriber: {:.1f}x".format(views / subs))
    ch_url = d.get("channel_url")
    if ch_url and "youtube" in (d.get("extractor") or "youtube"):
        med, n = channel_median(ch_url)
        if med:
            R.append("- Against the channel's normal: {:.1f}x (median of last {} videos is {:,})".format(
                views / med, n, int(med)))
    if age is not None:
        R.append("- Posted: {}-{}-{} ({} days ago). About {:,} views a day since.".format(
            up[:4], up[4:6], up[6:], age, int(views / max(age, 1))))
    R.append("- Length: {}m {}s".format(dur // 60, dur % 60))
    if likes is not None and views:
        R.append("- Likes: {:,} ({:.1f}% of views)".format(likes, 100 * likes / views))
    if comments is not None and views:
        R.append("- Comments: {:,} ({:.2f}% of views)".format(comments, 100 * comments / views))
    R.append("")
    R.append("## Title")
    R.append("- \"{}\" ({} characters, {} words)".format(title, len(title), len(title.split())))
    t = title_traits(d.get("title") or "")
    R.append("- Traits: " + (", ".join(t) if t else "none of the tracked ones"))
    R.append("")
    R.append("## Thumbnail")
    R.append("- " + (d.get("thumbnail") or "not given"))
    R.append("- Open it and judge by eye: subject, words, face, drawing or photo, split or grid.")
    R.append("")
    desc = clean((d.get("description") or "")[:400])
    if desc:
        R.append("## Description, first lines")
        R.append(desc)
        R.append("")
    ch = d.get("chapters") or []
    if ch:
        R.append("## Chapters (" + str(len(ch)) + ")")
        for c in ch[:25]:
            s = int(c.get("start_time") or 0)
            R.append("- {}:{:02d} {}".format(s // 60, s % 60, clean(c.get("title") or "")))
        R.append("")
    tags = d.get("tags") or []
    if tags:
        R.append("## Tags")
        R.append(", ".join(clean(x) for x in tags[:20]))
        R.append("")

    lines, meta = transcript(url)
    R.append("## What is said in the first 75 seconds")
    if lines:
        lang, total = (meta.split("|") + ["0"])[:2]
        seen, said = set(), []
        for start, text in lines:
            text = clean(text)
            if text in seen:
                continue
            seen.add(text)
            said.append((start, text))
        for start, text in said:
            R.append("- {:>4.0f}s  {}".format(start, text))
        first15 = sum(len(x.split()) for s, x in said if s <= 15)
        R.append("")
        R.append("- Words in the first 15 seconds: {} (about {:.1f} a second)".format(first15, first15 / 15))
        if dur and int(total):
            R.append("- Whole video: about {:,} words, {:.0f} a minute. Captions: {}.".format(
                int(total), int(total) / (dur / 60), lang))
    else:
        R.append("No captions could be read for this link. Watch the first minute and note: the first line, the first picture, the on-screen words, and the second the first payoff lands.")
    R.append("")

    if want_comments:
        cs = sorted(d.get("comments") or [], key=lambda c: -(c.get("like_count") or 0))[:15]
        if cs:
            R.append("## Most liked comments (what viewers reacted to)")
            for c in cs:
                R.append("- [{} likes] {}".format(c.get("like_count") or 0, clean((c.get("text") or "")[:220])))
            R.append("")

    R.append("## Missing, and how to get it")
    R.append("- Retention and click rate are private to the owner. Nobody outside can pull them.")
    R.append("- The thumbnail and the first frames need eyes on them. Open the link.")
    R.append("")
    report = "\n".join(R)
    sys.stdout.reconfigure(encoding="utf-8")
    print(report)
    if out_path:
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(report)


if __name__ == "__main__":
    main()
