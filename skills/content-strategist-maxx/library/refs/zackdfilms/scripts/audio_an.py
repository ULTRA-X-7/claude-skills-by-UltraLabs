"""Sound facts from the downloaded Shorts (local mp4, no network).
Per Short: integrated LUFS, true peak, time of first sound, level of first 1 s vs the rest,
sharp hits per 10 s in the first 3 s and in the rest, steady low end (music bed proxy), dips.
Usage: python -I audio_an.py
"""
import glob, json, os, re, subprocess, statistics as st
import numpy as np

SR = 16000

def pcm(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.int16).astype(np.float32) / 32768

def lufs(p):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True, errors="replace")
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    pk = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r.stderr)
    return float(i[-1]) if i else None, float(pk[-1]) if pk else None

def lowpass_energy(x, cut=150):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return float((np.abs(X[f < cut]) ** 2).sum() / ((np.abs(X) ** 2).sum() + 1e-12))

rows = []
for g in ("top", "low"):
    for p in sorted(glob.glob(f"{g}/*.mp4")):
        x = pcm(p)
        if len(x) < SR:
            continue
        hop = int(0.02 * SR)
        fr = x[: len(x) // hop * hop].reshape(-1, hop)
        db = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
        first = int(np.argmax(db > -45)) * 0.02
        jump = np.diff(db) > 9  # sharp onset over 20 ms
        n3 = int(3 / 0.02)
        hits3 = jump[:n3].sum() / 3 * 10
        hitsr = jump[n3:].sum() / max(1, (len(jump) - n3) * 0.02) * 10
        med = np.median(db)
        dips = int(((db < med - 15)[n3:]).sum() * 0.02 * 10) / 10
        lo = [lowpass_energy(x[i:i + SR]) for i in range(0, len(x) - SR, SR)]
        I, pk = lufs(p)
        rows.append({"group": g, "id": os.path.basename(p)[:-4], "lufs": I, "peak": pk, "first_sound_s": round(first, 2),
                     "first1s_vs_rest_db": round(float(np.mean(db[:50]) - np.mean(db[50:])), 1),
                     "hits10_first3s": round(float(hits3), 1), "hits10_rest": round(float(hitsr), 1),
                     "bass_share": round(float(np.median(lo)), 3), "dip_seconds": dips})

json.dump(rows, open("audio.json", "w"), indent=1)
for g in ("top", "low"):
    R = [r for r in rows if r["group"] == g]
    print(f"== {g} ({len(R)})")
    for k in ("lufs", "peak", "first_sound_s", "first1s_vs_rest_db", "hits10_first3s", "hits10_rest", "bass_share", "dip_seconds"):
        v = [r[k] for r in R if r[k] is not None]
        print(f"  {k:20} median {st.median(v)}   range {min(v)} to {max(v)}")
