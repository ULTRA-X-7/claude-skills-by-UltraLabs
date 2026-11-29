#!/usr/bin/env python3
"""digest_view: print a short form of a deepread result, for fast reading.

Usage: python digest_view.py <name.deep.json> [more]
Created by <your brand>. Free to use, not for sale.
"""
import json
import re
import statistics
import sys

sys.stdout.reconfigure(encoding="utf-8")
TRAITS = [("tool/brand", r"chatgpt|claude|gemini|gpt|openai|n8n|cursor|windows|nvidia|notebooklm|copilot|roblox|minecraft|gta|veo|sora|kling|midjourney"),
          ("number", r"\d"), ("I/My/We", r"^(i|my|we)\b"), ("question", r"\?"), ("brackets", r"[(\[]"),
          ("tutorial words", r"beginner|tutorial|course|guide|masterclass|how to"),
          ("time stated", r"\b\d+\s?(min|mins|minutes|hours?|hrs?|seconds?|days?)\b"),
          ("negative", r"fail|worst|dead|died|trap|wrong|problem|never|stop|destroy|kill|broke|scar|chaos|bad|ruin"),
          ("new/just", r"\b(new|just|finally|update)\b"), ("free", r"\bfree\b"), ("pipes/hashtags", r"[|#]")]
for path in sys.argv[1:]:
    d = json.load(open(path, encoding="utf-8"))
    W, L = d["winners"], d["losers"]
    print("=====", path.split("/")[-1].split("\\")[-1], "W", len(W), "L", len(L))
    if W and L:
        print("len min W/L: {}/{} | title chars W/L: {}/{}".format(
            int(statistics.median(r["duration"] for r in W) / 60), int(statistics.median(r["duration"] for r in L) / 60),
            int(statistics.median(len(r["title"]) for r in W)), int(statistics.median(len(r["title"]) for r in L))))
        for name, pat in TRAITS:
            w = 100 * sum(bool(re.search(pat, r["title"], re.I)) for r in W) / len(W)
            lo = 100 * sum(bool(re.search(pat, r["title"], re.I)) for r in L) / len(L)
            if abs(w - lo) >= 7:
                print("  {:16s} W {:3.0f}% L {:3.0f}% {:+.0f}".format(name, w, lo, w - lo))
    for r in d["deep"]:
        print("- {}x | {:,}v | {:,} subs | {}m | {} | {}".format(r["ratio"], r["views"], r["subs"], r["duration"] // 60,
                                                              r.get("date", "?"), r["title"][:95]))
        if r.get("first30"):
            print("    opens:", r["first30"][:270])
        if r.get("chapters"):
            print("    ch:", " / ".join(r["chapters"])[:170])
        for likes, text in (r.get("comments") or [])[:3]:
            print("    c[{}]: {}".format(likes, text[:125]))
    print("  losers:", " ## ".join(r["title"][:55] for r in sorted(L, key=lambda r: r["ratio"])[:7]))
