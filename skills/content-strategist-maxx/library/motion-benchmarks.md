# Motion benchmarks: pacing and rhythm, measured

Measured 2026-11-17 with `tools/measure_film.py`: 13 reference films, each downloaded small, measured frame by frame, then deleted. Raw numbers: `data/motion/measure/*.json`. Style recipes: `library/motion-styles.md`.

These are DATA, with one film per style for most styles. Treat a number as a lean, not a law. Run the same tool on your own render and compare.

## How to read the columns

- **Cuts/min:** hard cuts per minute. Slides, pushes and morphs inside one shot are not cuts.
- **Shot median:** half the shots are shorter than this. **p10 / p90:** the short end and the long end.
- **Open 15 s:** shot median in the first 15 seconds.
- **Still:** share of the film where nothing on screen moves.
- **Longest hold:** the longest stretch with nothing moving.
- **Speed shape:** inside each move, where the speed peaks. Early = fast start and soft landing. Middle = ease in and out. Late = speeds up into the end. Flat = constant speed, usually a slow camera drift.
- **WPM:** spoken words per minute (from captions).
- **Cut on phrase:** how much more often cuts land on the start of a spoken phrase than random cuts would. 1.0 = chance.

## The numbers

| Film | Style | Length | Cuts/min | Shot median | p10 / p90 | Open 15 s | Still | Longest hold | Speed shape (early / mid / late / flat) | WPM | Cut on phrase |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [Vox, accents](https://www.youtube.com/watch?v=2yzMUs3badc) | Vox | 9:00 | 14.2 | 3.1 s | 1.2 / 8.8 | 2.0 s | 71% | 10.6 s | 30 / 36 / 20 / 15 | 161 | 1.20 |
| [Bloomberg, Singapore](https://www.youtube.com/watch?v=YSMWN8VpY6A) | Newsroom | 7:00 | 19.7 | 2.5 s | 1.1 / 5.1 | 2.2 s | 49% | 8.6 s | 25 / 19 / 16 / 39 | 131 | 1.27 |
| [PolyMatter, McDonald's](https://www.youtube.com/watch?v=kJVj3vp-lho) | Newsroom | 9:06 | 4.9 | 7.1 s | 2.0 / 26.1 | 8.6 s | 60% | 16.0 s | 26 / 32 / 17 / 26 | 154 | 1.15 |
| [Kurzgesagt, half](https://www.youtube.com/watch?v=PXbVn-f_wuM) | Kurzgesagt | 3:33 | 14.6 | 2.7 s | 1.0 / 8.7 | 3.1 s | 38% | 10.7 s | 16 / 28 / 16 / 39 | 149 | 1.27 |
| [Apple, Mac mini](https://www.youtube.com/watch?v=3WpzNmY35S4) | Apple | 0:43 | 14.0 | 2.2 s | 1.2 / 9.4 | 2.6 s | 38% | 9.0 s | 11 / 32 / 47 / 11 | 138 | 1.1 |
| [Apple, Creator Studio](https://www.youtube.com/watch?v=ISYIEmQxs2M) | Apple | 0:35 | 10.3 | 3.0 s | 1.8 / 9.8 | 2.7 s | 41% | 5.0 s | 27 / 45 / 27 / 0 | no voice | |
| [Linear Agent](https://www.youtube.com/watch?v=mRql2VJ99gM) | SaaS | 0:55 | 8.7 | 5.6 s | 4.2 / 8.5 | 5.8 s | 95% | 14.9 s | too few moves | no voice | |
| [Notion 3.0](https://www.youtube.com/watch?v=R1cF4T4lgI4) | SaaS | 1:30 | 14.0 | 3.0 s | 1.3 / 7.8 | 4.5 s | 82% | 8.4 s | 43 / 29 / 29 / 0 | no voice | |
| [Figma Motion](https://www.youtube.com/watch?v=l3HuAYXyOTo) | SaaS | 1:08 | 12.3 | 4.0 s | 1.7 / 8.8 | 5.7 s | 18% | 1.2 s | 58 / 27 / 15 / 0 | no voice | |
| [Raycast Focus](https://www.youtube.com/watch?v=ykaj0pS4A1A) | SaaS | 0:51 | 30.7 | 1.6 s | 0.9 / 3.9 | 1.9 s | 78% | 9.5 s | 15 / 23 / 46 / 15 | no voice | |
| [Ordinary Folk, Bible Project](https://www.youtube.com/watch?v=XPdE68g0N5k) | Ordinary Folk | 1:42 | 5.3 | 4.5 s | 2.3 / 19.5 | 15.9 s | 62% | 15.7 s | 11 / 11 / 5 / 74 | no voice | |
| [Ordinary Folk, Spline](https://www.youtube.com/watch?v=sIfP9h-H23s) | Ordinary Folk | 1:25 | 21.9 | 2.4 s | 0.8 / 5.1 | 2.5 s | 60% | 2.7 s | too few moves | 129 | 1.18 |
| [Severance titles](https://www.youtube.com/watch?v=NmS3m0OG-Ug) | Title | 1:26 | 11.1 | 4.5 s | 1.6 / 9.9 | 3.7 s | 42% | 9.2 s | 36 / 14 / 36 / 14 | no voice | |
| The user's solar Reel v3 (own render) | Newsroom-ish | 0:39 | 9.2 | 5.8 s | 4.0 / 9.5 | 4.8 s | 77% | 2.9 s | 71 / 29 / 0 / 0 | 144 | 1.47 |

## What the numbers say

1. **Premium films hold still a lot.** Most are still 40 to 95% of the time. Linear is still 95% of the time, Notion 82%, Vox 71%. Premium is not constant motion. It is one move, then a hold long enough to read. Cheap motion keeps everything moving.
2. **Shots are short, holds are long.** Shot medians sit between 2.2 and 4.5 s in most films. Inside those shots, things land and stop. Talky explainers cut every 2.5 to 3 s.
3. **The voice sets the pace.** Explainers run 130 to 160 words a minute. Cuts land on phrase starts 15 to 27% more often than chance. Cut when a new thought starts, not on a timer.
4. **Openings run faster** in the newsroom style: Vox's first 15 s cut every 2.0 s against 3.1 s for the film. Not true for every style: Ordinary Folk opens on a 16 s held shot.
5. **Constant speed is not always cheap.** Slow camera drift over a still (flat speed) is 39 to 74% of moves in Bloomberg, Kurzgesagt and Ordinary Folk's Bible Project. A flat drift is the camera breathing. A flat slide on a UI element still looks robotic.
6. **Snappy UI films land soft.** Figma's moves peak early 58% of the time: fast start, soft landing. That is the ease-out the motion rules call for on entrances.
7. **Each style has its own tempo.** Raycast cuts 31 times a minute. Ordinary Folk's Bible Project cuts 5. Both are top work. Match the style, not an average.

## Targets by style

Ranges from the films above. Check your render against the style you picked.

| Style | Cuts/min | Shot median | Still share | Notes |
|---|---|---|---|---|
| Vox | 12 to 16 | 2.5 to 3.5 s | 60 to 75% | faster opening; 140 to 165 WPM |
| Newsroom | 5 to 20 | 2.5 to 7 s | 50 to 60% | slow drift over stills is normal |
| Apple | 10 to 14 | 2 to 3 s | 35 to 45% | the camera keeps moving, the type does not |
| SaaS | 9 to 30 | 1.5 to 5.5 s | 75 to 95% | pick calm (Linear) or punchy (Raycast) on purpose |
| Ordinary Folk | 5 to 22 | 2.4 to 4.5 s | about 60% | long held openings allowed |
| Title sequence | about 11 | about 4.5 s | about 40% | |

Short vertical Reels are not in this set. The HyperFrames vertical guide suggests shots of 1 to 2 s and a new beat every 2 to 4 s (EXPERT).

## The user's v3, against the targets

- Shot median 5.8 s against 2.5 to 3.5 s for explainers: about twice as long. Each beat holds one shot.
- Still 77%: in range for the calm styles.
- 144 WPM, and cuts land on phrases 47% more than chance: the cut-on-voice work is better than every reference.
- Next version: split each planet beat into two or three shots (wide, close, detail) to bring the median near 3 s.

## Not measured well

- **Beats.** Tempo was estimated from the mixed audio. Where the beat was strong enough to trust (Apple, Figma, Linear, Notion, Severance, Ordinary Folk), cuts did not land on beats more often than chance, except Notion (1.9 times). Treat cutting on the beat as unproven here.
- **Cuts inside graphics.** Hard cuts between two graphic frames on the same ground can be missed. On the user's v3 the tool found 6 of 7 cuts.
- **Speed shape is a proxy.** It measures all motion in a frame at once, so a camera move and an element move blur together.
- 360p copies, so frame-level detail is limited.
