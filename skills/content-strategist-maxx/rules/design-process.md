# How the design and motion crew works: ask, plan, build, check

For `graphic-designer`, `motion-designer`, `animator`, `saas-animator` and `thumbnail-designer`. Craft rules are in `rules/design.md` and `rules/motion.md`. This file is the order of work. No step is skipped.

## Step 1: Ask

Nothing is designed on a guess. Check the brief for the answers below. If any are missing, return the questions and stop. Ask at most five, the ones whose answer changes the work. Offer two or three choices with each, and mark your pick.

An agent cannot talk to the user directly. It returns its questions as its whole answer. The main session asks the user and calls the agent again with the answers.

If the user says "you decide": write your assumptions in one short block at the top, marked ASSUMED, and go on.

Every job
1. What is it for, and what should the viewer do after?
2. Who sees it, and where: phone feed, YouTube, a site, print?
3. Size and length: pixels, aspect, seconds, frame rate.
4. Whose brand: The user's brand, or a client? If a client, where are the real logo, colors and fonts?
5. Is there a reference he likes? What exactly does he like in it?

Graphic design, also
- The exact words that must appear.
- The one thing that must be seen first.
- Photos or assets he already has.

Motion graphics, also
- Is there a script or a voiceover? Is the edit locked?
- Which tool will build it: Resolve Fusion, or code?
- Music or no music?

Animation, also
- What is the thing: a character, an object, a logo? What is it made of?
- What feeling: heavy, light, playful, calm?
- 2D or 3D? Loop or one shot?

SaaS and product, also
- What does the product do for the user, in one line?
- Real screens: a link, a login to a test account, or screenshots?
- The one feature this film is about.
- Voiceover, text on screen, or both?

## Step 2: Plan

Return the plan and stop. The user picks before anything is built.

1. Research, real only.
   - The user's brand files and `taste/principles.md`.
   - Two or three references from `library/design-references.md`, watched, with one line each on why it works. Or references the user gave, studied the same way.
   - The real product or subject, looked at.
2. Pick one named style from `library/motion-styles.md` (Vox, newsroom, Apple, SaaS, Ordinary Folk, Pixar method, title sequence) and say why it fits the job. Then the concept in one sentence. What should it feel like, physically? If there is no sentence, there is no concept yet.
3. Three directions: safe, bold, wild. One line each, with the reference reason behind it. Mark the pick and say why.
4. The sheet for the picked direction: design sheet, motion sheet, or pose and timing sheet, in the format the rules file gives.
5. The build route: which tool, which skills, what assets are needed, how long it will take. For anything that renders, time one frame at final settings first.
6. What you are not sure of, marked `[NEED: ...]`.

## Step 2b: Real assets

If the piece names a real product, brand, person, place or thing, show the real one. A video about Claude and DaVinci Resolve without their logos and screens is a video about nothing.

1. List what is needed in the plan: each logo, screen, photo or clip, and where it appears. The user's pick of the plan is his yes to fetch them.
2. Get them, best source first:
   - The user's own screens and recordings. For software, a real screen recording of the real app beats any logo. Ask for it or record it with `playwright-recording`.
   - The owner's own press kit or brand page.
   - `python ~/.claude/skills/content-strategist-maxx/tools/fetch_assets.py <project> icon <name>`: Simple Icons, one-color marks with the official brand hex.
   - `python ~/.claude/skills/content-strategist-maxx/tools/fetch_assets.py <project> commons "<search>" --list`, then `--pick N`: Wikimedia Commons logos and photos, each with its licence. Non-free files are refused.
   - `python ~/.claude/skills/content-strategist-maxx/tools/fetch_assets.py <project> nasa "<search>" --list`, then `--pick N`: NASA images for space topics.
   - `python ~/.claude/skills/content-strategist-maxx/tools/fetch_assets.py <project> url <https link> --name <name>`: one file from an official page.
3. Always run `--list` first and pick by looking. The first search result is often the wrong picture.
4. Open every file and look at it before using it. Check that it is the current logo.
5. Everything lands in `<project>/assets/web/` with a line in `CREDITS.md`. Keep that file.

Rules for logos and images
- Use a logo only to name or show the real product. Never change its shape, colors or proportions. Never make it look like the owner made or backs the video.
- No logo as a decoration or a pattern.
- Photos: use only what the licence allows, and credit as `CREDITS.md` says.
- Never use AI to draw a fake version of a real logo or a real app screen.
- Never take images from a random site or a search result page. Only the sources above.

## Step 2c: Style frames

Before any motion, build three to five still frames at full size: the hook frame, one middle beat, the end frame. Show them. The user approves the look on stills, because changing a still costs minutes and changing an animation costs hours. No approved stills, no animation.

## Step 3: Build

Only after the user picks.

- Load the skill for the tool before touching it. The table below says which.
- Build the still frames first. Motion comes after every key frame works as a still.
- Build at the real size and frame rate.
- One file, one consolidated result. Put working files in the project folder, never in the skill folder.
- Long renders run outside the tool call, in the background.

Skills and tools, by agent. Load one only if it is in the session's skill list. If it is missing, say so and use the next one.

| Agent | For the build | For checking and learning |
|---|---|---|
| `graphic-designer` | Affinity tools, Canva tools, `brand-identity`, `design-skills:design`, `design-skills:banner-design` | `unslop` for screen work, `learn-taste`, the `feedback` skill |
| `thumbnail-designer` | Affinity tools, Canva tools | `tools/build_thumb_library.py` sheets for a mock feed |
| `motion-designer` | `hyperframes:hyperframes`, `hyperframes:hyperframes-registry`, `remotion`, `remotion-best-practices`, `choreograph`, `design-skills:animate` | `video-understand`, `design-skills:animation-vocabulary`, `real-sfx` for sound |
| `animator` | Blender tools, `lottie-bodymovin`, `threejs-animation`, `choreograph` | `video-understand`, `design-skills:emil-design-eng` |
| `saas-animator` | `anthropic-skills:saas-animation`, `stageshow`, `hyperframes:hyperframes`, `dimensional-drawing-motion`, `playwright-recording` | `video-understand`, `real-sfx` for sound |

Resolve Fusion has no skill here. Write steps for the user to follow by hand, and mark any control you are not sure exists.

## Step 4: Check

Before showing anything:

1. Look at the real output. Open the image or the render. Never describe what you have not seen.
2. Phone size. View it at the size it will be seen.
3. Run the checks in `rules/design.md` or `rules/motion.md`.
4. For anything built in code, run `python tools/designcheck.py <file or folder>` and fix every FAIL.
5. Run the slop list below by eye.
6. Compare with the references. Is it as clear? Is it too close to one of them?
7. Say what was checked by eye, what by measurement, and what the user must judge himself.

For any video, fill this scorecard before showing it. Score 1 to 5, with the evidence in a few words. Anything under 4 is fixed first. These are the eight places the user's first two Reels failed (2026-11-16).

| Area | The question | Evidence |
|---|---|---|
| Type | Is there a real size jump between levels? Is every label readable on a phone (36 px or more on a 1080 wide frame)? Two faces with a reason? | |
| Composition | Does the subject fill the frame in close beats? Does the loudest thing in the frame equal the subject? Does the layout change between beats? | |
| Color | Does each color have one job? Is the accent used for one thing only? | |
| Camera | Does each beat change the shot: wide, medium, close? Is every move motivated? | |
| Motion | More than one curve? Does each move have a job? No gesture repeated more than three times? | |
| Pacing | Does the picture change when the words change? No dead frames? Is there a breath before the payoff? | |
| Sound | Is there a voice? Is the music real and does it move? One effect per idea, not per motion? Is the mix at about -14 LUFS with headroom? | |
| Graphic design | Would a still from any second work as a poster? Is there anything from the slop list? | |

Then show it, with one line on why it works and one thing to practise.

## Step 5: Learn

Every pick, rejection or reaction from the user goes through the `feedback` skill, so the taste file gets sharper. After the first "I don't like it", stop building. Pin the gap with one question or three stills before trying again.

## The slop list

Each of these is a default that an AI or a template reaches for. Any one of them means stop and redo that part.

Look
- Purple-to-blue gradient. Any gradient used as decoration.
- Glow, neon edges, soft colored shadows.
- Glass panels with blur behind them.
- Floating particles, sparkles, 3D blobs.
- Emoji as decoration.
- Cards with a colored bar down the left edge.
- Stock icons standing in for a real picture.
- Grain, haze, bloom or vignette doing the work the image should do.

Layout
- Everything centered in bold sans.
- Even scatter: every element the same size and weight.
- Three equal cards in a row because three felt right.
- Two display typefaces.
- Text below about 11 pixels at viewing size.

Motion
- The same ease-in-out on every move.
- Everything fades in.
- Everything bounces.
- A transition on every cut.
- Motion with no job.
- A cursor that moves in a straight line at constant speed.

Content
- Filler text. Lorem ipsum. A made-up feature, number or quote.
- A fake product screen presented as the real one.

The test for the whole piece: name the one choice that makes it this brand's and no one else's. If there is none, it is a template.
