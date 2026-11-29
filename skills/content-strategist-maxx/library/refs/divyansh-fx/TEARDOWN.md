# divyansh.fx_ teardown (44 reels, pulled 2026-11-21)

Account: Divyansh, motion designer and video editor, 20.5K followers. Tool: After Effects (his timeline shows in most reels).
Everything here was measured from the 44 reels in `reels/`. Views come from the profile grid. Comments come from yt-dlp. Likes are hidden on most posts.

## 1. The big finding: the reel is a lead magnet, not just a portfolio piece

He posts the same piece 2 or 3 times, in different wrappers:

| Wrapper | What it looks like | Count | Median views | Comments per 100 views |
|---|---|---|---|---|
| **A. Timeline + keyword** | Finished piece small at top, his AE timeline below, text: `comment "spend" I'll send the project link in your DM` | ~22 | ~21K | **2.5 to 6.5** |
| **B. Full screen** | Just the finished piece, edge to edge | ~14 | ~15K | 0.05 to 0.2 |
| **C. Collage** | 3 phone screens of different client pieces playing together | ~7 | ~19K | low |

Same piece, two wrappers:
- "Attention is expensive": full screen got **496K views but 298 comments**. The timeline + `comment "spend"` version got 96.5K views and **4,088 comments**.
- The montage with `comment "faceless"` (327K views) got **16,290 comments**.

So: **full screen wins reach, keyword wins comments.** Every comment is a person in his DMs who wanted the file, which makes them a warm lead for paid work. Captions repeat it: "DM ME FOR PAID WORKS".
Confidence: medium. 44 posts, and one 496K outlier skews everything. But the comment gap (about 50x) is too large to be noise.

## 2. Design system (the look)

**Canvas**
- 1080x1920. Two worlds: bright white (17 of 44 reels, background about `#FDFDFD`) or near black with one coloured glow.
- One accent colour per piece, never two. Top reel: green `#0FBD00` (with `#0BA000` for shadow). Others: royal blue, gold, purple, red.
- The accent marks **only** the key word, the filled pill or the icon. Over 90% of the frame stays white or black.

**Type** (fonts identified by eye, likely, not confirmed)
- Headline: a tight grotesk, close to Inter Display or SF Pro Display, with slightly negative tracking. About 90 to 100 px at 1080 width.
- Accent word: a high-contrast **italic serif**, close to Instrument Serif or Playfair Italic. Example: "Your audience" in sans, then "*spends*" in green italic serif under it.
- That sans + italic serif swap is his signature. It appears in almost every white reel.
- Weakness: support lines are about 22 to 26 px. Unreadable on a phone.

**Elements he reuses**
- UI pills: filled accent vs outline, stacking in a loose grid ("They're clearer" / "Sharper" / "More intentional").
- Icon in a hexagon or circle badge, with thin leader lines to labels.
- Focus brackets (corner marks) around the key object.
- Soft blurred glow of the accent colour behind the key word. Used as a spotlight, not decoration.
- Stock cutout people, desaturated, with a brand-colour shape behind them (the "personal brand" reels).
- Floating cards with soft drop shadow (testimonials, dashboards, checklists).
- Hand-drawn ellipse that circles the final word ("It's leverage.").
- Rotated, faint `divyansh.fx_` watermark, and a logo end card.

## 3. Motion system (measured)

| Measure | Median | Middle half |
|---|---|---|
| Reel length | 18.7 s | 15.4 to 26.3 s |
| New layout ("beat") every | 3.0 s | 2.3 to 4.2 s |
| Transition takes | 1.0 s | 0.7 to 2.5 s |
| Hold on a finished layout | 1.2 s | 0.9 to 1.9 s |

- **Zero hard cuts in all 44.** Scene detection found none. Every change is a morph: the word slides, scales or swaps while the next object enters.
- Type builds word by word, often letter by letter with a blur-in.
- Heavy directional motion blur on anything fast (see the pills sliding in).
- Camera feel comes from big scale moves: the clock hand fills the frame, then pulls back.
- **The top reel is faster than his normal.** 14 beats in 26 s, a new layout every **1.55 s**. His median is 3.0 s.

## 4. Beat map of the top reel (496K, "Attention is expensive")

| Time | Words on screen | Visual |
|---|---|---|
| 0.0 to 1.5 s | Attention is *expensive* | Word builds, `$` signs pop around the green word |
| 1.5 to 3.0 s | Because *every second* | Giant clock hand sweeps, green arc |
| 3.0 to 4.0 s | Your audience *spends* | People icons, focus brackets on the centre one |
| 4.0 to 6.0 s | Trying to understand | Testimonial cards float in |
| 6.0 to 7.0 s | 6 ... 14 / Is a second | Counter ring fills |
| 7.0 to 11 s | Losing prospects / momentum / opportunities | Green hex icons build one by one |
| 11 to 14 s | The leading brands ... *Aren't louder.* | Word by word, then serif line alone |
| 14 to 21 s | They're clearer / Sharper / More intentional ... | Pills stack, filled and outline in turns |
| 21 to 24 s | Because clarity isn't an advantage. **It's leverage.** | Line types on, ellipse circles the last word |
| 24 to 26 s | logo | End card |

The story shape: **problem (attention costs) > proof (seconds, lost prospects) > turn (not louder) > answer (clearer) > punchline.** It is an ad for clarity that also proves he can make clarity. That is why agencies share it.

## 5. What to take, what to leave

Take:
1. One accent colour, used only on the word that carries the meaning.
2. Sans headline + italic serif accent word.
3. Morph, never cut. Every beat changes the layout in under 1 s, then holds about 1.2 s so it can be read.
4. Post each piece twice: full screen for reach, timeline + `comment "word"` for leads.

Leave:
- Tiny support text (under 11 px at phone size). It breaks our own rule.
- Stock suit-guy cutouts and generic SaaS dashboards. They read as template.
- Typos on screen ("They're cleare."). He ships fast and it shows.

## 6. Your version, one next step

Make **one 20 s piece** about an AI topic from your niche, in this grammar: white canvas, one accent colour (not his green), sans + italic serif, 8 beats at about 2.5 s each, no cuts. Build it in Fusion (DaVinci Resolve Free). Then post it twice: once full screen, once with your Fusion node graph under it and `comment "fuse"`.

## Files

- Here: `board_01..08.jpg` (every Reel at a glance, sorted by views), `top-reel-sheet.jpg` (top Reel, a frame every 0.5 s), `top-reel-type.jpg` (type close-ups), `summary.json` (numbers per Reel), `views.json`.
- Raw mp4s, per-Reel sheets and hold frames: `projects/ref-divyansh-fx/` (not in the repo, 107 MB).
- Rerun on any account: `tools/reel_analyze.py`, `tools/reel_holds.py`, `tools/reel_boards.py`.
