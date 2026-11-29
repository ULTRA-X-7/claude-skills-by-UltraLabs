"""Extract frames + measurements from every reel in ../reels.

Per reel (out/<id>/):
  sheet.jpg      contact sheet, 1 frame every 0.5 s, timestamps burned in
  cuts/NNN.jpg   one frame per detected cut (scene change > threshold)
  stats.json     duration, fps, cut times, avg shot length, palette, motion energy
Plus out/summary.json across all reels.
Usage: python -I reel_analyze.py <reels_dir> <out_dir>   then reel_holds.py, then reel_boards.py
Get reels: open the profile /reels/ page in a browser (lists ~40 without login; scroll and collect /reel/<id>/ links),
then per id: yt-dlp -f "bv*+ba/b" --merge-output-format mp4 -o "%(id)s.%(ext)s" --write-info-json https://www.instagram.com/reel/<id>/
yt-dlp cannot read the profile URL itself.
"""
import json, subprocess, sys, re
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

REELS, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
SCENE_T = 0.15


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf8", errors="replace")


def probe(p):
    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
             "stream=width,height,r_frame_rate:format=duration", "-of", "json", str(p)])
    j = json.loads(r.stdout)
    s = j["streams"][0]
    n, d = s["r_frame_rate"].split("/")
    return float(j["format"]["duration"]), float(n) / float(d), s["width"], s["height"]


def frames_at(p, fps, w=270):
    """Decode at fps into numpy frames (small, for stats + sheet)."""
    h = w * 16 // 9
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", f"fps={fps},scale={w}:{h}",
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
    a = np.frombuffer(r.stdout, np.uint8)
    return a.reshape(-1, h, w, 3), w, h


def cuts(p, d):
    r = run(["ffmpeg", "-v", "info", "-i", str(p), "-vf",
             f"select='gt(scene,{SCENE_T})',showinfo", "-vsync", "vfr", "-q:v", "3",
             str(d / "cuts" / "%03d.jpg")])
    return [round(float(t), 2) for t in re.findall(r"pts_time:([\d.]+)", r.stderr)]


def palette(frames, k=6):
    px = frames[:, ::4, ::4].reshape(-1, 3).astype(np.float32)
    q = (px // 24).astype(int)  # coarse bins, then mean colour per top bin
    keys = q[:, 0] * 10000 + q[:, 1] * 100 + q[:, 2]
    u, inv, cnt = np.unique(keys, return_inverse=True, return_counts=True)
    out = []
    for i in np.argsort(-cnt)[:k]:
        c = px[inv == i].mean(0).astype(int)
        out.append({"hex": "#%02X%02X%02X" % tuple(c), "share": round(cnt[i] / len(px), 3)})
    return out


def sheet(frames, w, h, step, path, cols=8):
    rows = -(-len(frames) // cols)
    S = Image.new("RGB", (cols * w, rows * (h + 18)), (20, 20, 20))
    dr = ImageDraw.Draw(S)
    for i, f in enumerate(frames):
        x, y = (i % cols) * w, (i // cols) * (h + 18)
        S.paste(Image.fromarray(f), (x, y + 18))
        dr.text((x + 4, y + 3), f"{i * step:.1f}s", fill=(240, 240, 240))
    S.save(path, quality=82)


summary = []
for p in sorted(REELS.glob("*.mp4")):
    rid = p.stem
    d = OUT / rid
    (d / "cuts").mkdir(parents=True, exist_ok=True)
    dur, fps, W, H = probe(p)
    f2, w, h = frames_at(p, 2)
    sheet(f2, w, h, 0.5, d / "sheet.jpg")
    ct = cuts(p, d)
    f10, _, _ = frames_at(p, 10, 90)
    diff = np.abs(np.diff(f10.astype(np.int16), axis=0)).mean(axis=(1, 2, 3)) if len(f10) > 1 else np.zeros(1)
    lum = f2.mean(axis=(1, 2, 3))
    bounds = [0] + ct + [dur]
    shots = np.diff(bounds)
    meta = {}
    ij = REELS / f"{rid}.info.json"
    if ij.exists():
        m = json.loads(ij.read_text(encoding="utf8"))
        meta = {k: m.get(k) for k in ("description", "like_count", "comment_count", "upload_date", "view_count")}
    st = {
        "id": rid, "duration": round(dur, 2), "fps": fps, "res": f"{W}x{H}",
        "cuts": ct, "n_cuts": len(ct), "avg_shot_s": round(float(shots.mean()), 2),
        "cuts_per_10s": round(len(ct) / dur * 10, 1),
        "motion_energy_mean": round(float(diff.mean()), 2),
        "motion_energy_p90": round(float(np.percentile(diff, 90)), 2),
        "still_ratio": round(float((diff < 1.0).mean()), 2),  # share of time nearly static (holds)
        "mean_luma": round(float(lum.mean()), 1), "dark_bg": bool(lum.mean() < 70),
        "palette": palette(f2), **meta,
    }
    (d / "stats.json").write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf8")
    summary.append(st)
    print(rid, st["duration"], st["n_cuts"], st["avg_shot_s"], flush=True)

(OUT / "summary.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False), encoding="utf8")
print("done", len(summary))
