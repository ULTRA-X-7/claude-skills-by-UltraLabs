#!/usr/bin/env python3
"""audio_measure: measure the sound of the first seconds of YouTube videos.

For each video it fetches only the first N seconds of audio, measures it, and
deletes the audio. Nothing is kept but the numbers.

Measured:
  lufs        loudness of the opening (ffmpeg ebur128, integrated)
  range_db    gap between loud and quiet moments (95th minus 10th percentile of short-term level)
  bass_pct    share of time with steady low-end energy under 150 Hz: a rough sign of a music bed
  hits_10s    sharp jumps in level per 10 seconds: a rough count of sound hits, cuts and stressed words
  dips        moments at least 0.25 s long that fall 15 dB under the middle level: pauses and drop-outs
  first_dip   second of the first such dip

These are rough. Speech makes "hits" too, and bass can be a deep voice. Use them
to compare groups, not to judge one video.

Usage:
  python audio_measure.py <deepread .deep.json> [more] --out sound.json [--each 6] [--secs 35]
  python audio_measure.py --ids ID1,ID2 --out one.json

Needs yt-dlp, ffmpeg and numpy.
Created by <your brand>. Free to use, not for sale.
"""
import glob
import json
import os
import re
import statistics
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

import numpy as np

SR = 22050


def measure(vid, secs):
    out = {"id": vid}
    with tempfile.TemporaryDirectory() as d:
        subprocess.run([sys.executable, "-m", "yt_dlp", "-f", "bestaudio/best", "--no-playlist",
                        "--download-sections", "*0-{}".format(secs), "-o", os.path.join(d, "a.%(ext)s"),
                        "https://www.youtube.com/watch?v=" + vid], capture_output=True, timeout=240)
        files = [f for f in glob.glob(os.path.join(d, "a.*")) if not f.endswith(".part")]
        if not files:
            return out
        wav = os.path.join(d, "m.raw")
        r = subprocess.run(["ffmpeg", "-v", "info", "-y", "-i", files[0], "-t", str(secs), "-ac", "1", "-ar", str(SR),
                            "-af", "ebur128", "-f", "f32le", wav], capture_output=True, text=True, errors="replace")
        m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
        if m:
            out["lufs"] = float(m[-1])
        if not os.path.exists(wav):
            return out
        x = np.fromfile(wav, dtype=np.float32)
    if len(x) < SR * 5:
        return out
    hop = SR // 20                                     # 50 ms frames
    n = len(x) // hop
    fr = x[:n * hop].reshape(n, hop)
    db = 20 * np.log10(np.sqrt((fr ** 2).mean(axis=1)) + 1e-7)
    med = float(np.median(db))
    out["range_db"] = round(float(np.percentile(db, 95) - np.percentile(db, 10)), 1)
    # steady low end: energy under 150 Hz in half-second windows
    win = SR // 2
    k = len(x) // win
    spec = np.abs(np.fft.rfft(x[:k * win].reshape(k, win) * np.hanning(win), axis=1)) ** 2
    freqs = np.fft.rfftfreq(win, 1 / SR)
    low = spec[:, (freqs > 40) & (freqs < 150)].sum(axis=1)
    tot = spec.sum(axis=1) + 1e-12
    out["bass_pct"] = round(100 * float(((low / tot) > 0.08).mean()))
    # hits: frame-to-frame jumps of 9 dB or more, at least 0.2 s apart
    jump = np.diff(db)
    idx = np.where(jump >= 9)[0]
    hits, last = 0, -10
    for i in idx:
        if i - last >= 4 and db[i + 1] > med - 6:
            hits += 1
            last = i
    out["hits_10s"] = round(hits / (n / 200), 1)
    # dips: 5 or more frames in a row 15 dB under the median
    quiet = db < med - 15
    dips, run, first = 0, 0, None
    for i, q in enumerate(quiet):
        run = run + 1 if q else 0
        if run == 5:
            dips += 1
            if first is None and i > 10:
                first = round(i / 20, 1)
    out["dips"] = dips
    if first is not None:
        out["first_dip"] = first
    return out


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

    outp = opt("--out", "sound.json")
    each = int(opt("--each", 6))
    secs = int(opt("--secs", 35))
    ids = opt("--ids")
    jobs = []
    if ids:
        jobs = [{"id": i, "group": "one", "niche": "-", "title": ""} for i in ids.split(",")]
    for p in args:
        d = json.load(open(p, encoding="utf-8"))
        niche = os.path.basename(p).split(".")[0]
        W = sorted(d["winners"], key=lambda r: -r["ratio"])[:each]
        L = sorted(d["losers"], key=lambda r: r["ratio"])[:each]
        jobs += [{"id": r["id"], "group": "winner", "niche": niche, "title": r["title"]} for r in W]
        jobs += [{"id": r["id"], "group": "loser", "niche": niche, "title": r["title"]} for r in L]
    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(lambda j: dict(j, **measure(j["id"], secs)), jobs))
    json.dump(res, open(outp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sys.stdout.reconfigure(encoding="utf-8")
    ok = [r for r in res if "range_db" in r]
    print("measured", len(ok), "of", len(res))
    for g in ("winner", "loser", "one"):
        rows = [r for r in ok if r["group"] == g]
        if not rows:
            continue
        line = [g, "n=" + str(len(rows))]
        for key in ("lufs", "range_db", "bass_pct", "hits_10s", "dips"):
            v = [r[key] for r in rows if key in r]
            if v:
                line.append("{} {:.1f}".format(key, statistics.median(v)))
        fd = [r["first_dip"] for r in rows if "first_dip" in r]
        if fd:
            line.append("first_dip {:.1f}s ({} of {})".format(statistics.median(fd), len(fd), len(rows)))
        print(" | ".join(line))


if __name__ == "__main__":
    main()
