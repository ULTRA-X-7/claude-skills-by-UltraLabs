# Motion style library: how the best studios actually make it

Read 2026-11-17. Two kinds of evidence for every style:

- MAKER: the people who make it, in their own words, from full captions in `data/motion/`. Times in brackets.
- SEEN: a frame sheet of a real film, about 30 stills across the whole film, looked at by me. Sheets show layout, color, type and how scenes change. They do not show easing or timing. Raw data: `data/motion/style_films_2026-11-17.json`.

Pick one style per film. Mixing two looks reads as no look. Never copy a frame, a character or a palette from these films. Take the reason it works.

## The one rule under every style

A motion piece is only as good as its still frame. Somrat Dutta (Indian School of Motion, 150k subscribers) puts it plainly: pause your work; if the frame is not good design, motion is just moving a poorly designed frame [2:27]. He calls glow plugins a band-aid on a broken frame [0:00]. Ordinary Folk say the same from the studio side: find the right movement for the design, never bend the design to what the software does easily [1:02:29].

So every style below starts with its still frame, then its motion.

---

## 1. Vox explainer (also Johnny Harris, who built Vox's map workflow)

**Feels like:** a smart friend's notebook. Paper, pencil lines, a highlighter, real footage and real documents, all on one desk.

**SEEN:** [Why some Asian accents swap Ls and Rs](https://www.youtube.com/watch?v=2yzMUs3badc), Vox, 9 min, 3.9M views.
- Ground: warm off-white paper with a faint texture. Dark scenes are real interview footage, not dark graphics.
- Line diagrams drawn thin, like pencil, with one soft highlighter color (pink, orange, green) filling the part being explained.
- Real material carries it: interview clips, film clips, a map, real script characters used as graphics.
- Type is small and quiet. The picture and the voice explain; text labels.
- Mixed media: a cut-out photo sits on the paper next to a hand-drawn diagram.

**MAKER, Johnny Harris, "How I Make My Maps"** ([GsojLuJpe_0](https://www.youtube.com/watch?v=GsojLuJpe_0)), who brought this workflow to Vox in 2014 [2:30]:
- Maps are drawn in Illustrator with every country on its own layer, then brought into After Effects [8:53].
- To highlight a country: a solid color layer masked to its shape [8:53].
- Newer workflow: the GeoLayers plugin with a custom map style designed in Mapbox Studio, so the map is styled exactly as the story needs [12:05, 13:39].

**MAKER, Vox team Q&A** ([FpKY9KaZJC0](https://www.youtube.com/watch?v=FpKY9KaZJC0)): they choose stories "that can only be explained on a map", and ask what they can point a camera at and what they can animate [0:48]. Tool: After Effects [4:05].

**Recipe**
- Ground: paper #F2EDE4 or similar with real paper scan texture. Ink lines 3 to 4 px, slightly rough.
- One highlighter color per film, at about 60% opacity, laid behind the subject like a marker stroke.
- Real assets every few seconds: a document, a photo cut-out, a clip, a map. Use `tools/fetch_assets.py`.
- Camera: slow pushes across a big flat-lay or map; moves follow the voice.
- Motion: lines draw on (stroke reveal), highlighter wipes on left to right, cut-outs drop in with a small shadow.
- Sound: voice first, light music, paper and pencil foley.

**Cheap version:** stock icons, clip-art maps, every element bouncing, no real footage, highlighter on everything.

**Fits the user:** infotainment, AI news, any "why did this happen" story. Strongest match for his niche.

---

## 2. Newsroom documentary (Bloomberg Originals, PolyMatter, Wendover)

**Feels like:** an investigation file. Archive photos, real documents and one red line that tells you the answer.

**SEEN:** [How Singapore Got So Crazy Rich](https://www.youtube.com/watch?v=YSMWN8VpY6A), Bloomberg Originals, 7 min, 5.0M views.
- Cream paper ground with grain. Black and white archive portraits cut out and placed on it.
- One accent: red. A red dot, a red rule beside a section label ("| Manufacturing"), one red line on a chart.
- Charts are plain: thin gray axes, one red series, a short title top left.
- Big numbers sit in a black label box: "$420 billion".
- Real city footage between graphic beats.

**SEEN:** [How McDonald's Really Makes Money](https://www.youtube.com/watch?v=kJVj3vp-lho), PolyMatter, 9 min, 4.0M views.
- Light gray ground. Real objects shot from above or cut out: a gavel, a contract, sticky notes, a receipt, a burger.
- Real brand logos used to name real companies (Subway, KFC, McDonald's).
- Tables and bar charts in one brand red.
- Constant mix: object graphic, then real footage, then chart.

**Recipe**
- Ground: paper or light gray with grain. Ink type, one red or one brand accent.
- Cut-out archive photos and real documents. Section labels with a short accent rule.
- Charts: build them from the real numbers, one highlighted series, label the line directly (no legend).
- Big stat: ink box, bone text, the number at 160 px or more.
- Camera: slow drift across objects; the chart draws on with the voice.

**Cheap version:** stock 3D icons, rainbow charts, a legend box, fake documents, numbers with no source.

**Fits the user:** AI business stories, "how X makes money", model launches with real numbers.

---

## 3. Kurzgesagt (flat illustrated science)

**Feels like:** a picture book for adults. Every frame is an illustration worth pausing.

**MAKER, "How to Make a Kurzgesagt Video in 1200 Hours"** ([uFk0mgljtns](https://www.youtube.com/watch?v=uFk0mgljtns)):
- Writing is the bottleneck. A script takes weeks to years, and experts fact-check it [0:55].
- Sketch first: visual metaphors, transitions between ideas, which scenes need most care [1:45].
- About 200 panels per video, drawn in Illustrator. They have a library but draw most from scratch so each video looks its own [1:45].
- Two to three illustrators for 8 to 12 weeks, then two to three animators for 8 to 10 weeks [1:45, 2:39].
- Characters are rigged. Apart from a few time-saving plugins, everything that moves is moved by hand [2:39].
- Music is composed for the finished video. Sound effects are a full layer most people never notice [3:33].
- At least 1,200 hours per video [4:24].

**SEEN:** [You Will Only Like Half of This Video](https://www.youtube.com/watch?v=PXbVn-f_wuM), 3.5 min, 5.8M views.
- Saturated flat color on deep blue or purple grounds. A recurring bird character.
- Dense, layered scenes. Glowing screens and lights are part of the look.

**Recipe and warning**
- This look needs illustration skill and hundreds of hours. A cheap copy is the most common slop on YouTube: same birds, same purple, same glow.
- For the user: take the method (sketch the metaphor first, one illustration per idea, everything moved by hand, original music), not the look. Glow and purple are on his banned list.

---

## 4. Apple product film

**Feels like:** a calm, confident object. Huge space, one thing, perfect light.

**SEEN:** [The new Mac mini with M6](https://www.youtube.com/watch?v=3WpzNmY35S4), Apple, 43 s, 34.8M views.
- White studio on a paper sweep, no visible floor line. The real product, centered, very small in a lot of space.
- A real hand touches it first. Then it turns playful: it grows yellow cartoon arms, becomes a robot with tools.
- Joke: the serious object does something silly. The product never stops being the hero.

**SEEN:** [Introducing Apple Creator Studio](https://www.youtube.com/watch?v=ISYIEmQxs2M), Apple, 35 s.
- Black ground. One short white phrase per beat: "Loop it." "Select it." "Write it." "Scrap it." "Move it." "Upscale it."
- Each word acts out its meaning: "Write it" is handwritten, "Scrap it" drops into a trash can, "Select it" turns green.
- Real app screens shown big. Price and app names at the end.

**MAKER, Apple design evangelists, WWDC26 "Principles of great design"** ([Xa9L2yx_QH8](https://www.youtube.com/watch?v=Xa9L2yx_QH8)):
- Design is making something with intention [0:07].
- Simple is not minimal. Hiding everything makes a screen look minimal, not simple [10:53].
- Clarity comes from hierarchy: order, spacing and contrast, so the most important thing is always the most obvious [11:42].
- Craft starts with high-quality materials: fonts, colors, graphics, and animation that feels fluid and responds at once [14:15].
- Delight is not confetti added at the end. Name the feeling first, then reinforce it [15:57].

**MAKER, WWDC25 "Design foundations"** ([dGcqqA3Sl-o](https://www.youtube.com/watch?v=dGcqqA3Sl-o)): squint, see where the eye goes, make the most important thing larger or higher in contrast [13:24, 14:14]. Use a small palette with simple rules. Use the accent color rarely, on what is selected or tappable [15:55, 16:45].

**Tutorial view** ([NaughtyyJuan, 5j4HmfgPCDI](https://www.youtube.com/watch?v=5j4HmfgPCDI), a fan's guide, lower confidence): white ground, SF Pro (bold titles, regular body), rounded corners, breathing room, motion "subtle, smooth and quick", text slides up from behind a mask, word by word with a stagger [1:36 to 3:11].

**Recipe**
- One object or one phrase per beat. Everything else is empty.
- Real product or real UI. Real hands. Real light with a soft contact shadow.
- Type: one family, two weights. Phrases of one to three words, 120 to 200 px.
- Motion: short and exact. Text rises from behind a mask. The word does what it says.
- Humor from the object behaving unexpectedly, not from effects.
- Sound: tight music cuts on each phrase, small real foley (a click, a slide).

**Cheap version:** a white background with SF Pro and nothing to say. Glass panels with glow. Fake device mockups. Every word fading up the same way.

**Fits the user:** AI tool launches, Claude and GPT feature videos, SaaS work for clients. Pair with `saas-animator`.

---

## 5. SaaS launch film (Linear, Notion, Figma, Raycast)

Already in `library/design-references.md` with frame notes. In short:
- Linear: near-black, the real app in perspective, lit one line at a time. Restraint.
- Notion: off-white, hand-drawn faces, real UI, one accent. Warm.
- Figma: one flat color per scene, giant real UI, a big cursor.
- Raycast: the feeling first, the product late.

**Recipe:** real product screens rebuilt cleanly, one feature per beat, a camera that moves with purpose, the cursor as the actor, one accent. Full motion grammar in `rules/motion.md`, "Product and SaaS animation".

---

## 6. Ordinary Folk (design-led 2D and 3D animation)

**Feels like:** a moving poster. Simple shapes, perfect color, every frame composed.

**SEEN:** [The Bible Project, "God" montage](https://www.youtube.com/watch?v=XPdE68g0N5k), Ordinary Folk, 1.7 min.
- Very few elements: a square, a dot, a line, soft painted clouds of color.
- Big empty grounds, pale or deep. Fine lines drift through dark space.
- Color arrives in one burst and leaves again.

**MAKER, School of Motion with Ordinary Folk, "How to Design for Animation"** ([YHUBasYeDD8](https://www.youtube.com/watch?v=YHUBasYeDD8), 70 min):
- Each frame is designed knowing it affects the frames before and after it [14:23].
- Abstraction: reduce a complex object (a chainsaw) to a few shapes that still read [31:08].
- Color scripts first: smear colors over the storyboard before any style frame, and see the whole film's color at once [37:33, 39:09].
- Some saturated pairs buzz side by side (their example: teal and pink). A neutral blue between them calms it [37:33].
- Rules help: value structure, complementary, triad, split complementary, spot color [41:36].
- Curves read as cute and safe, points read as tension. Balance them in a character [47:15].
- Step back: a clever 3D flip you spent three days rigging is wrong if it does not fit the direction [55:18].
- Keep the animation faithful to the style frames, even when that takes extra effort nobody else will notice [1:02:29].

**Recipe:** color script, then style frames, then animation that matches them exactly. Few shapes. Strong value contrast. One color event per scene.

---

## 7. Pixar (character animation)

Pixar style means feature 3D character animation. Nobody makes it alone in a week. What transfers is the method.

**MAKER, Pixar animators and riggers via Insider, "How Pixar's Movement Animation Became So Realistic"** ([QbhsMLD9Hb0](https://www.youtube.com/watch?v=QbhsMLD9Hb0)), seven artists who worked on Soul:
- Every move starts from reference footage of the real action. They filmed musicians' hands for Coco and Soul [2:27, 8:58].
- A rig is a puppet with controls. Woody had 596 controls in 1995 and over 7,000 by Toy Story 4 [0:49].
- More controls are not always better. For Toy Story 3 they removed controls so the toys moved like toys [5:46].
- Character through limits: a regal character had blinks and nods removed so she held still [10:37].
- Their aim is emotion that feels real, not physics that looks perfect [12:16].

**MAKER, the twelve principles** come from Frank Thomas and Ollie Johnston at Disney. See `library/design-masters.md` (Alan Becker's series).

**Recipe for the user (Blender or 2D)**
- Film yourself doing the action first. Animate from that reference.
- Decide the character's limits before animating: what it never does tells us who it is.
- Pose to pose, strong silhouettes, then timing. Squash and stretch on soft things only.
- Appeal: simple shapes, clear face, one readable emotion per shot.

**Cheap version:** a generic 3D mascot that floats and waves, no reference, no weight, every move the same speed.

**Note:** an attempt to pull a Pixar short for a frame sheet returned a fan re-upload of a different film, so no Pixar film is in the SEEN list. Watch official Pixar uploads directly.

---

## 8. Title sequence (Severance by extraweg)

In `library/design-references.md`. One idea shown many ways, tiny figure in vast space, one accent color with a job.

---

## 9. Sleek kinetic Reel (Instagram motion-design style, measured on divyansh.fx_)

Teardown: `library/motion-teardowns.md` section 3b and `library/refs/divyansh-fx/`.

Recipe:
1. Ground: white (or near black). One accent colour from the subject, never two, never his green. It marks only the word or object that carries the meaning.
2. Type: one grotesk for every line, one word per line swapped to an italic serif in the accent. Headline about 9% of frame width. Nothing under 40 px at 1080 wide (his tiny support lines fail this).
3. One idea per layout. 7 to 9 layouts in 20 s: a new one every 2.3 to 3 s, transition 0.6 to 1 s, hold 1 to 1.5 s so it reads. Faster (1.5 s) only for a list or a punch run.
4. Morph, never cut: the old word slides or scales out while the next element enters on the same move. Motion blur on fast moves; ease out on entries, never one ease on everything.
5. Kit to pick from (two or three per piece, not all): filled vs outline pills, icon badge with leader lines, corner brackets on the hero object, counter ring, floating card with soft shadow, hand-drawn circle on the last word.
6. Script shape: problem, proof, turn ("but"), answer, punchline. End on the brand card.
7. Build in Fusion: Text+ with Follower for word builds, Transform + Motion Blur on, a soft blurred accent shape behind the key word (subtle, not neon glow).

The user's twist (required, not optional): real AI screens, prompts and logos as the "cards" instead of stock people and fake dashboards. That is the part no template has.

---

## 10. App-UI brand spot (measured on kreatively.ke)

Teardown: `library/motion-teardowns.md` section 3c and `library/refs/kreatively-ke/`.

Recipe:
1. Pick one real brand people use every day (for India: Zomato, Swiggy, Blinkit, Rapido, a UPI app). Get its real logo with `tools/fetch_assets.py`. Caption says "concept", tags the brand, never implies they paid.
2. Story = the user's real path in the app: want something, open the app, pick, pay with the method people really use, done. 5 to 6 beats in 12 to 18 s.
3. Ground: light neutral (around `#ECECEF`), flat. The brand colour is the one accent (a word, a button, the map route). No soft blobs, no glow behind the logo.
4. Type: one condensed grotesk for every line, one word in the brand colour. Nothing under 40 px at 1080 wide, including UI text: rebuild screens bigger than life, with only the parts that tell the story.
5. Motion: continuous. Cards flip in 3D, the phone turns, items fly into place with motion blur, and the next move starts before the last one fully settles. Only the line the viewer must read holds (at least 1 s).
6. End on the brand's logo, then "made by" with the user's mark.

Variant, the **self-ad story**: the same recipe, but the brand is the user and the path is the client hiring him (search, find, see work, book, done). His best-performing format by far (859K, one data point).

---

## Choosing a style

| Job | Style | Why |
|---|---|---|
| Why did X happen, history, geopolitics, AI news | 1 Vox or 2 Newsroom | real material and a map or chart carry the proof |
| How a company or model makes money, launch numbers | 2 Newsroom | charts and documents |
| AI tool or app feature | 4 Apple or 5 SaaS | the real product as hero |
| Big idea, emotional, abstract | 6 Ordinary Folk | shapes and color carry feeling |
| A character or mascot | 7 Pixar method | reference and limits |
| Opening titles for a series | 8 Title sequence | one idea, many ways |
| A 15 to 30 s motion-graphics Reel, kinetic type, a portfolio piece | 9 Sleek kinetic Reel | measured on a 44-Reel account; morph-only, one accent |
| A spec ad for a real app or brand, or a Reel that sells the user's own service | 10 App-UI brand spot | measured on a 23-Reel account; real UI as hero, continuous motion |

## What separates premium from cheap, across all of them

| Premium | Cheap |
|---|---|
| A real thing on screen: footage, document, product, map | stock icons and clip art |
| One idea per beat | three things moving at once |
| One accent with one job | a rainbow |
| Lots of empty space | every corner filled |
| Moves timed to the voice | moves timed to nothing |
| Each move designed for this frame | a preset applied to every layer |
| Original or carefully chosen music, foley under it | a stock loop at one level |
| Weeks of iteration (Kurzgesagt: 1,200 hours) | one pass, shipped |

## Gaps

- No film was measured in motion (cut length, ease curves, hold times). Frame sheets only.
- Vox's own animators did not speak about motion in what was pulled. Johnny Harris covers maps only.
- No Pixar film was looked at. No Apple motion designer spoke; Apple's talks are about interface design.
- No Indian studio work studied yet.
