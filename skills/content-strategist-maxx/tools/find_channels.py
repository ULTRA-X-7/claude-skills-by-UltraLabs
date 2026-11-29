#!/usr/bin/env python3
"""find_channels: turn creator names into YouTube channel links.

Usage: python find_channels.py "Varun Mayya" "Tech Burner" ...
Prints one line per name: name | channel | subscribers | url
It takes the channel of the top search hit, so check the name matches.
Created by <your brand>. Free to use, not for sale.
"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor


def find(name):
    out = subprocess.run([sys.executable, "-m", "yt_dlp", "--flat-playlist", "--dump-json",
                          "ytsearch4:" + name], capture_output=True, text=True, encoding="utf-8",
                         errors="replace", timeout=120).stdout
    words = [w.lower() for w in name.split()]
    best = None
    for line in out.splitlines():
        try:
            d = json.loads(line)
        except ValueError:
            continue
        ch = (d.get("channel") or "")
        if d.get("channel_url") and all(w in ch.lower().replace(" ", "") or w in ch.lower() for w in words[:1]):
            best = (ch, d.get("channel_url"))
            break
        if best is None and d.get("channel_url"):
            best = (ch + " (check)", d.get("channel_url"))
    return name, best


def main():
    names = sys.argv[1:]
    if not names:
        sys.exit(__doc__)
    sys.stdout.reconfigure(encoding="utf-8")
    with ThreadPoolExecutor(6) as ex:
        for name, best in ex.map(find, names):
            print("{} | {} | {}".format(name, best[0] if best else "not found", best[1] if best else ""))


if __name__ == "__main__":
    main()
