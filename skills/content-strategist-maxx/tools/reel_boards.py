"""Overview boards: each row = one reel, 8 evenly spaced frames. 6 reels per board, sorted by views.
Usage: python -I reel_boards.py <reels_dir> <frames_dir> <out_dir>
Views: optional <reels_dir>/views.json {"<reel id>": views}. Instagram hides views from yt-dlp,
so read them off the profile grid in a browser (each reel tile shows its view count).
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

REELS, FR, OUT = map(Path, sys.argv[1:4])
OUT.mkdir(parents=True, exist_ok=True)
_vj = REELS / "views.json"
VIEWS = json.loads(_vj.read_text()) if _vj.exists() else {}

TW, TH, N, LAB = 150, 267, 8, 22


def frames(p, dur):
    ts = [dur * (i + 0.5) / N for i in range(N)]
    out = []
    for t in ts:
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(p), "-frames:v", "1",
                            "-vf", f"scale={TW}:{TH}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
        a = np.frombuffer(r.stdout, np.uint8)
        out.append(Image.fromarray(a.reshape(TH, TW, 3)) if a.size == TW * TH * 3 else Image.new("RGB", (TW, TH)))
    return out


ids = sorted([p.stem for p in REELS.glob("*.mp4")], key=lambda i: -VIEWS.get(i, 0))
rows = []
for i in ids:
    st = json.loads((FR / i / "stats.json").read_text(encoding="utf8"))
    rows.append((i, st, frames(REELS / f"{i}.mp4", st["duration"])))

for b in range(0, len(rows), 6):
    chunk = rows[b:b + 6]
    B = Image.new("RGB", (TW * N, len(chunk) * (TH + LAB)), (30, 30, 30))
    dr = ImageDraw.Draw(B)
    for r, (i, st, fs) in enumerate(chunk):
        y = r * (TH + LAB)
        v = VIEWS.get(i)
        dr.text((6, y + 5), f"#{b + r + 1}  {i}  views={v or 'pinned'}  {st['duration']}s  beats={st.get('n_beats')}",
                fill=(255, 220, 120))
        for k, f in enumerate(fs):
            B.paste(f, (k * TW, y + LAB))
    B.save(OUT / f"board_{b // 6 + 1:02d}.jpg", quality=85)
print("boards", -(-len(rows) // 6))
