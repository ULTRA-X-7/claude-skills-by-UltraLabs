#!/usr/bin/env python3
"""measure_film: measure the pacing, rhythm and motion of a film, in numbers.

Works on a YouTube id (downloads a small copy to a temp folder, measures it,
deletes it) or on a local video file (your own render). Measures:

  cuts       shot count, cuts per minute, median and spread of shot length,
             how the pace changes from the opening to the rest
  holds      share of time where nothing moves, and the longest still hold
  motion     how much of the film moves, and an easing proxy: inside each
             move, where the speed peaks (early = fast start and soft landing,
             middle = ease in and out, late = speeds up, flat = linear)
  speech     words per minute, and whether cuts land on phrase starts more
             often than chance (needs captions or a transcript)
  music      an estimated tempo, and whether cuts land on beats more often
             than chance

Every "more than chance" number is a lift: 1.0 means no better than random,
2.0 means twice as often as random.

Usage:
  python measure_film.py <youtube id or file> [--words transcript.json] [--json out.json] [--label name]
Created by <your brand>. Free to use, not for sale.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

import cv2
import numpy as np


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def fetch(vid, tmp):
    url = "https://www.youtube.com/watch?v=" + vid
    base = [sys.executable, "-m", "yt_dlp", "--no-playlist", "-q", "--no-warnings"]
    run(base + ["-f", "bv*[height<=360][ext=mp4]/bv*[height<=480]/worst", "-o", os.path.join(tmp, "v.%(ext)s"), url])
    run(base + ["-f", "ba[ext=m4a]/ba", "-o", os.path.join(tmp, "a.%(ext)s"), url])
    run(base + ["--skip-download", "--write-subs", "--write-auto-subs", "--sub-langs", "en,en-orig", "--sub-format", "json3",
                "-o", os.path.join(tmp, "c.%(ext)s"), url])
    meta = run(base + ["-J", "--skip-download", url])
    try:
        m = json.loads(meta.stdout)
    except Exception:
        m = {}
    v = next((os.path.join(tmp, f) for f in os.listdir(tmp) if f.startswith("v.")), None)
    a = next((os.path.join(tmp, f) for f in os.listdir(tmp) if f.startswith("a.")), None)
    caps = sorted(os.path.join(tmp, f) for f in os.listdir(tmp) if f.endswith(".json3"))
    return v, a, (caps[0] if caps else None), m


def words_from_json3(path):
    d = json.load(open(path, encoding="utf-8"))
    out = []
    for ev in d.get("events", []):
        t0 = ev.get("tStartMs", 0)
        for s in ev.get("segs", []) or []:
            w = (s.get("utf8") or "").strip()
            if w and w != "\n":
                out.append((t0 + s.get("tOffsetMs", 0)) / 1000)
    return sorted(set(out))


def words_from_transcript(path):
    d = json.load(open(path, encoding="utf-8"))
    ws = d.get("words", d) if isinstance(d, dict) else d
    return sorted(w["start"] for w in ws if "start" in w)


def video_stats(path):
    cap = cv2.VideoCapture(path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    prev_h = prev_g = None
    hd, md = [], []
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        sm = cv2.resize(fr, (160, int(160 * fr.shape[0] / fr.shape[1])), interpolation=cv2.INTER_AREA)
        hsv = cv2.cvtColor(sm, cv2.COLOR_BGR2HSV)
        h = cv2.calcHist([hsv], [0, 1, 2], None, [16, 8, 8], [0, 180, 0, 256, 0, 256])
        h = cv2.normalize(h, h).flatten()
        g = cv2.GaussianBlur(cv2.cvtColor(sm, cv2.COLOR_BGR2GRAY), (3, 3), 0).astype(np.float32)
        if prev_h is not None:
            hd.append(cv2.compareHist(prev_h, h, cv2.HISTCMP_BHATTACHARYYA))
            md.append(float(np.mean(np.abs(g - prev_g))))
        prev_h, prev_g = h, g
    cap.release()
    return fps, np.array(hd), np.array(md)


def find_cuts(hd, md, fps):
    cuts = []
    n = len(hd)
    for i in range(n):
        lo, hi = max(0, i - 15), min(n, i + 16)
        win = np.delete(hd[lo:hi], i - lo)
        thr = max(0.2, np.median(win) + 6 * (np.median(np.abs(win - np.median(win))) + 0.01))
        if hd[i] > thr and hd[i] == hd[lo:hi].max() and md[i] > 3:
            if not cuts or i - cuts[-1] > fps * 0.25:
                cuts.append(i)
    return cuts


def tempo(audio, tmp):
    wav = os.path.join(tmp, "mono.wav")
    run(["ffmpeg", "-v", "error", "-y", "-i", audio, "-ac", "1", "-ar", "22050", wav])
    import wave
    w = wave.open(wav)
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    sr = w.getframerate()
    hop, nfft = 512, 2048
    frames = 1 + (len(x) - nfft) // hop
    if frames < 100:
        return None
    win = np.hanning(nfft)
    spec = np.abs(np.stack([np.fft.rfft(x[i * hop:i * hop + nfft] * win) for i in range(frames)]))
    spec = np.log1p(spec[:, :400])
    flux = np.maximum(0, np.diff(spec, axis=0)).sum(axis=1)
    flux = (flux - flux.mean()) / (flux.std() + 1e-9)
    hz = sr / hop
    ac = np.correlate(flux, flux, mode="full")[len(flux) - 1:]
    lags = np.arange(len(ac))
    bpm = 60 * hz / np.maximum(lags, 1)
    ok = (bpm >= 70) & (bpm <= 180)
    lag = lags[ok][np.argmax(ac[ok])]
    strength = float(ac[lag] / ac[0])
    period = lag / hz
    best, phase = -1, 0
    for ph in np.linspace(0, period, 24, endpoint=False):
        idx = (np.arange(ph, len(flux) / hz, period) * hz).astype(int)
        idx = idx[idx < len(flux)]
        s = flux[idx].mean()
        if s > best:
            best, phase = s, ph
    beats = np.arange(phase, len(flux) / hz, period)
    return {"bpm": round(60 / period, 1), "strength": round(strength, 3), "beats": beats}


def lift(events, targets, tol, total):
    """how much more often events land within tol of a target than random times would"""
    if len(events) < 3 or len(targets) < 3 or total <= 0:
        return None
    t = np.array(sorted(targets))
    hits = sum(1 for e in events if np.min(np.abs(t - e)) <= tol)
    grid = np.linspace(0, total, 4000)
    chance = np.mean([np.min(np.abs(t - g)) <= tol for g in grid])
    return round((hits / len(events)) / max(chance, 1e-6), 2), round(hits / len(events), 2), round(float(chance), 2)


def measure(src, words_path=None, label=None):
    tmp = tempfile.mkdtemp(prefix="measure_")
    try:
        meta = {}
        if os.path.exists(src):
            v, a, cap = src, src, None
        else:
            v, a, cap, meta = fetch(src, tmp)
            if not v:
                return {"id": src, "error": "download failed"}
        fps, hd, md = video_stats(v)
        n = len(md) + 1
        dur = n / fps
        cuts = find_cuts(hd, md, fps)
        bounds = [0] + [c + 1 for c in cuts] + [n]
        shots = np.diff(bounds) / fps
        cut_t = [(c + 1) / fps for c in cuts]
        # holds and motion, cut frames removed
        m = md.copy()
        for c in cuts:
            m[max(0, c - 1):c + 2] = 0
        still_thr = 0.6
        still = m < still_thr
        holds, run_len = [], 0
        for s in still:
            if s:
                run_len += 1
            else:
                if run_len:
                    holds.append(run_len / fps)
                run_len = 0
        if run_len:
            holds.append(run_len / fps)
        # easing proxy on clean moves
        moving = m >= 1.2
        segs, i = [], 0
        while i < len(m):
            if moving[i]:
                j = i
                while j < len(m) and moving[j]:
                    j += 1
                if j - i >= max(6, int(fps * 0.25)) and not any(i <= c <= j for c in cuts):
                    segs.append(m[i:j])
                i = j
            else:
                i += 1
        shapes = {"early peak (fast start, soft end)": 0, "middle peak (ease in and out)": 0, "late peak (speeds up)": 0, "flat (linear)": 0}
        for sg in segs:
            sm = np.convolve(sg, np.ones(3) / 3, mode="same")
            if np.std(sm) / (np.mean(sm) + 1e-9) < 0.2:
                shapes["flat (linear)"] += 1
                continue
            p = np.argmax(sm) / max(1, len(sm) - 1)
            key = "early peak (fast start, soft end)" if p < 0.35 else ("middle peak (ease in and out)" if p <= 0.65 else "late peak (speeds up)")
            shapes[key] += 1
        tot = max(1, sum(shapes.values()))
        # pace over time
        first = [s for s, b in zip(shots, bounds[:-1]) if b / fps < 15]
        out = {
            "id": src, "label": label or meta.get("title", os.path.basename(src))[:70], "channel": meta.get("channel"),
            "seconds": round(dur, 1), "fps": round(fps, 2), "shots": len(shots),
            "cuts_per_min": round(len(cuts) / dur * 60, 1),
            "shot_median_s": round(float(np.median(shots)), 2), "shot_p10_s": round(float(np.percentile(shots, 10)), 2),
            "shot_p90_s": round(float(np.percentile(shots, 90)), 2), "shot_longest_s": round(float(shots.max()), 1),
            "first15_shot_median_s": round(float(np.median(first)), 2) if first else None,
            "still_share": round(float(still.mean()), 2), "longest_hold_s": round(max(holds) if holds else 0, 1),
            "holds_over_1s": int(sum(1 for h in holds if h >= 1)),
            "motion_mean": round(float(m.mean()), 2), "moves_measured": int(sum(shapes.values())),
            "ease_shapes": {k: round(v / tot, 2) for k, v in shapes.items()},
        }
        ws = None
        if words_path:
            ws = words_from_transcript(words_path)
        elif cap:
            ws = words_from_json3(cap)
        if ws:
            ws = [w for w in ws if w < dur]
            speech = (ws[-1] - ws[0]) if len(ws) > 1 else 0
            out["words_per_min"] = round(len(ws) / speech * 60) if speech > 0 else None
            phrase = [ws[0]] + [b for a_, b in zip(ws, ws[1:]) if b - a_ >= 0.45]
            out["phrase_starts"] = len(phrase)
            lf = lift(cut_t, phrase, 0.3, dur)
            if lf:
                out["cut_on_phrase_lift"], out["cut_on_phrase_share"], out["cut_on_phrase_chance"] = lf
        if a and os.path.exists(a):
            tp = tempo(a, tmp)
            if tp:
                out["bpm_est"], out["beat_strength"] = tp["bpm"], tp["strength"]
                lf = lift(cut_t, list(tp["beats"]), 0.07, dur)
                if lf:
                    out["cut_on_beat_lift"], out["cut_on_beat_share"], out["cut_on_beat_chance"] = lf
        return out
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    words = jout = label = None
    for flag in ("--words", "--json", "--label"):
        if flag in a:
            k = a.index(flag)
            val = a[k + 1]
            del a[k:k + 2]
            if flag == "--words":
                words = val
            elif flag == "--json":
                jout = val
            else:
                label = val
    r = measure(a[0], words, label)
    print(json.dumps(r, indent=1, ensure_ascii=False))
    if jout:
        json.dump(r, open(jout, "w", encoding="utf-8"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
