# kreatively.ke teardown (23 Reels, pulled 2026-11-21)

Account: Kreatively, motion designer in Kenya, 8,783 followers. Bio: "Turning your static images into unique motion", a booking site link, an Invideo partner link. Tools: After Effects (timeline visible in the desk shots).
Measured with `tools/reel_analyze.py`, `reel_holds.py`, `reel_boards.py`. Views from the profile grid, comments from yt-dlp. Only 23 Reels show without login.

## 1. The big finding: the best Reel is an ad for hiring him, told as the client's story

**"Still looking for an editor?"** got **859K views** (his next best is 79K, his median about 12K) and 906 comments. In 12 s it plays the whole journey of a client who hires him:

| Time | What happens |
|---|---|
| 0 to 1.5 s | "Still looking for an editor" builds word by word |
| 1.5 to 3.5 s | Instagram logo, the search bar types "Where can I get an editor", the result is his profile |
| 4 to 6.5 s | "Look no..." "Get quality edits", his real work on stacked cards, "Book a project" |
| 7 to 8.5 s | a "+ Apply" button is clicked, it turns to "Booked" |
| 9 to 10.5 s | a Request a Project screen, then Client Feedback: retention, quick turnaround, attention to detail |
| 11 to 12 s | "Project Completed. Thank you for working with us." |

The pitch is the content. A viewer who needs an editor sees himself in it; an editor sees a slick piece and shares it. Confidence: one Reel, so SEEN, not a rule. But it is 70x his median.

## 2. His four formats

| Format | Count | Views | What it is |
|---|---|---|---|
| **Self-ad story** | 1 | 859K | the client's journey of hiring him (above) |
| **Sponsored tool** | 5 | 15K to 79K | Invideo collabs: "Stop using different applications", "Looking for premium SFX?", an MCP into Claude. Hook = "Stop ..." or "Looking for ...?" |
| **Spec ad for a local brand** | 11 | 3K to 46K | unsolicited motion ads for Kenyan brands, tagged in the caption: Glovo (46K), Kenya Airways (31K), Carrefour, Uber Eats, Pizza Hut, Bolt, Burger King, Domino's, Kilimall. Real logos, recreated app screens, maps with pins, M-Pesa and Airtel Money on the payment screen |
| **Desk POV meme** | 5 | 5K to 15K | the piece on his monitor in a dark room with the AE timeline below, text like "POV: the average video editor at 3am" |

Every caption ends "(Click the link in bio to book a project)". He gets clients through the link in bio, not comment keywords. Comments stay low (0.1 to 1 per 100 views). Compare divyansh.fx_: comment keyword, 2.5 to 6.5 per 100 views.

## 3. Look

- Ground: light grey-white (`#E9E9EE` area) with large soft blurred blobs in the brand's colour (blue for Glovo's sky, red for Kilimall). Some dark openers with a glow behind the logo.
- Type: a **condensed** grotesk, tight, close to SF Pro Display Condensed (by eye, GUESS). One word in the brand colour ("Just the *lowest prices* in your pocket", "The *fastest* way to move").
- The hero is always a **real thing**: the brand's logo, its app screens rebuilt as clean cards, a phone, a map, a product photo, the payment methods people really use there.
- Weak spots: glow behind logos, soft blobs (both banned in our taste), very small UI text, some posts left at 1920x1080 or 1080x1080 instead of vertical.

## 4. Motion (DATA, 23 Reels)

| Measure | kreatively.ke | divyansh.fx_ |
|---|---|---|
| Length | 15.6 s | 18.7 s |
| New layout every | 4.1 s | 3.0 s |
| Hold on a finished layout | 0.85 s | 1.2 s |
| Share of time nearly still | **16%** | 33% |
| Transition | 1.6 s | 1.0 s |

- He almost never stops. Long continuous moves: cards flip in 3D, phones rotate, items fly in with heavy motion blur, and the camera keeps drifting.
- Text builds with blur and a slight 3D tilt, then the next thing is already moving.
- Shorter Reels (12 to 19 s) than divyansh.fx_, and the top one is only 12 s.

## 5. What to take, what to leave

Take:
1. **The self-ad story**: show your offer as the viewer's own journey, in UI they know (search, profile, book, done). For the user: "Still looking for someone to build your AI automation?" or "Still editing Reels yourself?"
2. **Spec ads for local brands people use every day**, tagged: for India, Zomato, Swiggy, Blinkit, Rapido, UPI apps. Real logos and real payment methods make it feel local. Label it a concept, never imply the brand paid.
3. Keep the real product as the hero in every beat.
4. A hook that names the viewer's problem: "Still looking for...", "Stop using...".

Leave:
- Glow, soft colour blobs, tiny UI text.
- Never-still motion with 0.85 s holds: fine for a portfolio piece, too fast for text that must be read.
- Posting landscape or square files as Reels.

## Files

- `boards/board_01..04.jpg` every Reel at a glance, sorted by views
- `frames/<id>/sheet.jpg`, `frames/<id>/holds/`, `frames/summary.json`
- Raw mp4s and per-Reel frames: `projects/ref-kreatively-ke/` (not in the repo)
- Here: boards, `top-reel-sheet.jpg` (the 859K self-ad, a frame every 0.5 s), `summary.json`, `views.json`
