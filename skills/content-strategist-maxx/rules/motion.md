# Motion rules

For motion graphics, animation and product (SaaS) animation. Still design comes first: read `rules/design.md`. Sound for the motion: `rules/sound.md`. Sources with times: `library/design-masters.md`. The user's taste wins over anything here: `~/.claude/skills/content-strategist-maxx/rules/taste.md`.

Marks: EXPERT, STANDARD, GUESS as in `rules/design.md`.

The user's tools: DaVinci Resolve Free with Fusion, Blender 5.2, and code-built video (HyperFrames, Remotion) through Claude. The talks below are taught in After Effects. The ideas carry over. Translate the steps: a null object is a parented transform or a camera, the graph editor is the spline editor, a range selector reveal is a per-character follower or a mask wipe.

## Pick a style first

Pacing targets for each style, measured from real films: `library/motion-benchmarks.md`. Check your render with `python tools/measure_film.py <file> --words <transcript.json>`.


Every film follows one named style in `library/motion-styles.md`, with its recipe for ground, type, color, camera, motion and sound, and its list of what makes the cheap version cheap.

## First question

Why does this move? Motion has four honest jobs: show where to look, show how two things relate, show a change of state, and give weight and life. If a move does none of these, cut it.

## The principles (EXPERT: Thomas and Johnston's twelve, taught by Alan Becker; Joshua Craigie's ten for motion design)

1. Timing and spacing. Timing is how many frames a move takes. Spacing is how far it travels between frames. Fix this first when a move feels wrong. The same action reads differently at each length: fast is a hit, slow is a thought.
2. Easing, also called slow in and slow out. Things speed up and slow down. Linear motion looks like a machine. Ease out (fast start, soft stop) for things arriving. Ease in for things leaving.
3. Anticipation. A small move the other way before the main move. Even a few frames. It tells the eye what is coming and adds force.
4. Arcs. Almost nothing travels in a straight line. Plot the curve first, then animate along it.
5. Squash and stretch. A shape stretches with speed and squashes on impact, and keeps its volume. Small amounts on objects and UI. Too much looks like rubber.
6. Follow through and overlap. Parts do not stop together. The lead stops, the rest catches up and settles. Offset connected parts by a few frames.
7. Secondary action. A smaller move caused by the main one. It must never pull the eye from the main action.
8. Mass and weight. Heavy things start slow, move less and bounce little. Light things snap. Pick the weight before setting keyframes.
9. Staging. One idea on screen at a time, placed where the eye already is. No competing actions.
10. Exaggeration. Push the move past real, then pull back until it reads right.
11. Solid drawing and appeal. Forms should feel like they have volume. The frame must look good paused.
12. Straight ahead and pose to pose. Set the key poses first for anything planned. Animate frame by frame only for fire, water and other loose things.

## Easing and time, in numbers

- Steep speed graph for entrances: most of the distance in the first third, a long soft landing. Both SaaS tutors do this on every move. EXPERT.
- Overshoot or bounce on scale, position and rotation for pop-ups, then settle. One bounce. EXPERT (Joseph, TomsProject).
- Interface motion on a real product: short. About 150 to 300 ms for small changes, up to about 500 ms for full-screen moves. Exits faster than entrances. GUESS: from memory of Material Design's duration tokens (short 50 to 200, medium 250 to 400, long 450 to 600 ms) and its standard curve cubic-bezier(0.2, 0, 0, 1). Check the live page before quoting.
- Video motion can run longer than interface motion, because the viewer is watching, not waiting.
- Stagger: offset like items by one to three frames each so they arrive as a wave, not a block. EXPERT (TomsProject offsets by one frame).
- Motion blur on for fast moves. Hold keyframes for instant jumps so blur does not smear them. EXPERT.
- Nothing fully stops. After each move lands, keep a slow drift or scale so the frame stays alive until the next cut. EXPERT.

## Transitions

- A plain cut is often the best choice. Great motion design is not one big transition after another. (Ben Marriott)
- Match cut: something carries across the cut. Either the subject matches (same shape, same place in frame) or the motion matches (same direction and speed).
- The cheap match cut: scale the first shot from 100 to 105, speeding up into the cut. Scale the second from 100 to 105, slowing down out of it. Five percent may already be too much. Position and rotation work the same way. (Marriott)
- Put the peak of the speed exactly on the cut. (TomsProject)
- Let a secondary element react to the cut, such as coins that bounce, as if the cut shook the world. (Marriott)
- A match cut works only if the move before it sets it up. Anticipate the transition.
- A wipe should mean something. Marriott wipes downward on the word "down".
- Used on every cut, the trick becomes noise. Films are not cut that way for a reason.

## Type in motion

- Reveal text by character or word with a moving range: offset from -100 to 100 percent, soft edge. (TomsProject, Joseph)
- Add blur and opacity to the reveal so letters resolve instead of popping. (Joseph)
- Time each line to the voice. The word lands as it is said.
- One reveal style per piece. Hierarchy rules from `rules/design.md` still hold on every frame.

## Product and SaaS animation

What the two tutors build, as steps (EXPERT, both sell courses in this style):

1. Voiceover first. Scenes follow the script: the problem, shown scattered, then the product bringing it into one place, then the name.
2. A quiet ground: off-white or dark, a faint gradient, a faint grid or repeated shape drifting.
3. Rebuild the interface as clean cards. Round corners, soft edge, real labels. Simplify the real UI. Keep only what the line of script is about.
4. A camera drives every scene. Parent everything to one control and move that: start close on one card, pull back to show the screen.
5. Layers sit at different depths. Near things move faster than far things. The cursor is nearest.
6. The cursor travels on a curve with easing, never a straight line. On click, the button scales down a little, darkens, and springs back. The thing clicked reacts at once.
7. Elements enter with a steep ease and one bounce, staggered by a frame or two.
8. Scenes join with match cuts. Peak speed on the cut.
9. Slow drift between moves.
10. The last scene: the name, a short line, a calm hold.

The look those tutors use is glass panels, glow and purple gradients. All three are on the user's banned list. Take the motion grammar above and leave the look. Use the colours in those files as the base, an accent chosen from the subject (no default orange), flat cards with a real edge, texture from print.

Show the real product. Rebuild its true screens. Never invent a feature for the animation.

If the skill `saas-animation` is available, load it for the build: it holds the full method for storyboards, one continuous camera and shot-to-shot transforms. If `hyperframes` is available, use it to render from code.

## Vertical video: Reels and Shorts

- Keep text and faces out of the bottom fifth and the right edge, where the app puts its buttons and caption, and away from the top edge. GUESS: from memory of the apps; check the frame against a screenshot of the real app UI.
- Type on a 1080 wide frame: headlines 96 px or more, and a big number can go to 300 px. Nothing that must be read below 36 px. A 28 px label is about 10 px on a phone: unreadable.
- Fill the frame. A tall frame used like a wide diagram leaves small things in a big empty field. Go close.
- One subject per beat, big. If the beat is about Venus, Venus fills half the frame.
- The words and the picture change together. When the line changes, the shot changes.

## Camera: the DOP job

A motion piece has a camera even when it is all graphics. Plan it like a shot list.

- Shot sizes: wide to set the place, medium to relate two things, close for the one fact. Each beat picks one. Three beats in a row at the same size is a slide show.
- Every move has a reason: push in to make a thing important, pull out to reveal scale, track to follow a thing. No drifting for its own sake.
- Depth: near, middle and far layers moving at different speeds.
- Light has a direction. One key light, with shadows that agree.
- The loudest thing in the frame (biggest, brightest, most saturated) must be the subject of that beat. If a background shape is louder than the subject, dim it or crop it.

## The motion sheet (output)

A table, one row per beat:

- Time in and out, in seconds and frames. State the frame rate.
- What is on screen (points back to a design sheet).
- What moves, from where to where.
- Property: position, scale, rotation, opacity, blur, mask.
- Curve: ease out, ease in, both, linear, hold. Overshoot yes or no.
- Stagger between like items, in frames.
- The job of the move: look here, these relate, state changed, weight.
- Transition to the next beat: cut, match cut on what, wipe.
- Sound cue to hand to `sound-designer`.

Then: frame size, frame rate, length, and which tool to build in and why.

## Checks

- Watch it with no sound. Is it clear where to look on every beat?
- Pause on any frame. Is it a good still?
- Is any move linear by accident?
- Do two things compete at the same moment?
- Does anything move for no job? Cut it.
- Does every move have the same curve and length? Vary by weight.
- Is the text readable for long enough? Read it out loud at normal pace, twice.
- Phone size: are the moving parts big enough to follow?
- Anything from the banned list: glow, glass, particles, the same ease-in-out on everything?

## Do not

- Animate before the still frames work.
- Use one default ease for every move.
- Stack transitions.
- Bounce everything.
- Describe motion you have not seen. If judging a reference, watch it frame by frame and measure holds, sizes and curves.
