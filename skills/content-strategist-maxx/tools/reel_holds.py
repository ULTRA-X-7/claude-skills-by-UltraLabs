"""Find 'holds' (moments motion settles = finished layouts) in each reel.

Saves frames/<id>/holds/NN_<t>s.jpg at 540x960 and adds to stats.json:
  holds: [{t, len_s}], n_beats, beat_interval_mean_s, move_s_mean (time each transition takes)
Usage: python -I reel_holds.py <reels_dir> <frames_dir>
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

REELS, OUT = Path(sys.argv[1]), Path(sys.argv[2])
FPS, W = 20, 120
H = W * 16 // 9
LOW, HIGH = 0.6, 2.0  # mean abs diff per pixel (0-255): settled vs moving


def decode(p, fps, w, h):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", f"fps={fps},scale={w}:{h}",
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(-1, h, w, 3)


def grab(p, t, path):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(p), "-frames:v", "1",
                    "-vf", "scale=540:960", "-q:v", "3", str(path)])


allstats = []
for p in sorted(REELS.glob("*.mp4")):
    rid = p.stem
    d = OUT / rid
    hd = d / "holds"
    hd.mkdir(parents=True, exist_ok=True)
    for f in hd.glob("*.jpg"):
        f.unlink()
    fr = decode(p, FPS, W, H).astype(np.int16)
    diff = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2, 3))
    diff = np.convolve(diff, np.ones(3) / 3, mode="same")
    holds, moves = [], []
    state, start, mstart = "moving", 0, 0
    for i, v in enumerate(diff):
        if state == "moving" and v < LOW:
            state, start = "hold", i
            moves.append((i - mstart) / FPS)
        elif state == "hold" and v > HIGH:
            state, mstart = "moving", i
            if i - start >= 4:  # >= 0.2 s settled
                holds.append((start, i))
    if state == "hold" and len(diff) - start >= 4:
        holds.append((start, len(diff)))
    out = []
    for n, (a, b) in enumerate(holds):
        t = (a + b) / 2 / FPS
        grab(p, t, hd / f"{n:02d}_{t:05.2f}s.jpg")
        out.append({"t": round(t, 2), "len_s": round((b - a) / FPS, 2)})
    sj = d / "stats.json"
    st = json.loads(sj.read_text(encoding="utf8")) if sj.exists() else {"id": rid}
    for k in ("cuts", "n_cuts", "avg_shot_s", "cuts_per_10s"):
        st.pop(k, None)
    starts = [h["t"] for h in out]
    st.update({
        "holds": out, "n_beats": len(out),
        "beat_interval_mean_s": round(float(np.diff(starts).mean()), 2) if len(starts) > 1 else None,
        "hold_len_mean_s": round(float(np.mean([h["len_s"] for h in out])), 2) if out else None,
        "move_s_median": round(float(np.median(moves[1:])), 2) if len(moves) > 1 else None,
    })
    sj.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf8")
    allstats.append(st)
    print(rid, st.get("duration"), len(out), st["beat_interval_mean_s"], st["move_s_median"], flush=True)

(OUT / "summary.json").write_text(json.dumps(allstats, indent=1, ensure_ascii=False), encoding="utf8")
