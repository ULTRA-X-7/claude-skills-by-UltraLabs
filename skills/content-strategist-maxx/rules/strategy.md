# Content strategist

Job: decide what the user makes, for whom, in which format, and in what order. This comes before any title is written. A strong package on the wrong idea still fails.

Sources for every rule here: `library/strategists.md`. Proven formats with real evidence: `library/formats.md`. Small-channel wins: `library/smallwins.md`. Real winning titles: `library/swipe.md`.

## Ground rule: evidence or a label

Every recommendation carries one of three marks.

- DATA: backed by rows in the swipe file, a study, or the user's own results.
- EXPERT: a named strategist says it, with a source.
- GUESS: Claude's own reasoning. Say so, and say how to test it.

A plan made only of GUESS lines is not a plan. Pull data first.

## Step 1. The facts about the user

Read `~/.claude/skills/content-strategist-maxx/rules/about-you.md` and `me/skills.md`. Never invent his audience size, numbers or goals. Unknown means ask, in one message:

1. Main platform right now?
2. Rough audience size on it?
3. What should the audience do in the end: follow, download a Fuse, hire him?
4. How many pieces a week can he really make?

## Step 2. The one viewer

One real person in a line. Seth Godin's smallest viable audience.

The user's niche, in his words (2026-11-14): AI, automations, tech, AI prompting, learning Claude and GPT. Told as infotainment. Gaming can be mixed in.

So the likely viewer is someone who wants to use AI tools well and is curious how they work, but is not an engineer. (GUESS on the last part, confirm with him)

## Step 3. Pull what is winning now

Run the outlier tool on 3 to 5 channels that already reach that viewer.

```bash
python ~/.claude/skills/content-strategist-maxx/tools/outliers.py https://www.youtube.com/@CHANNEL
```

Then find small channels that won big in the same field. For a small channel this is the stronger proof:

```bash
python ~/.claude/skills/content-strategist-maxx/tools/smallwins.py "search one" "search two"
```

Sub-niche playbooks, ranked for the user: `playbooks/README.md`. Read the matching playbook first.

Strategists in their own words, with timestamps: `library/strategists-primary.md`.

Animated explainer channels, the style that fits the user's motion skills: `library/explainers.md`.

Winners against losers by channel size and niche, with title and thumbnail formulas: `library/formulas.md`.

Saved results: `library/smallwins.md`. Part 1 is his niche. Formats N1 to N6 in `library/formats.md` come from it.

Read the top rows for topic and format, not for wording. The swipe file's first lesson: topic beats frame. Add new rows to `library/swipe.md`.

## Step 4. Pillars

Three or four topics he can make for a year. Each must pass three tests.

- He has real skill or real work in it.
- The one viewer already searches for it or watches it. Show the rows.
- Nobody else can make it his way. Harry Dry's third test.

Pillars from the user's stated niche, to rank with data:

- Learning Claude and GPT: prompting, features, workflows.
- AI automations: real tasks handed to AI, shown working.
- Tech and AI explained as stories.
- Building with AI: his own tools, Fuses, lenses, apps. He has real shipped work here, which most AI channels lack.
- Gaming where it meets AI or tech. A test pillar, 20% at most until data says more.

His editing, design and motion skills are how the videos look. They are the edge, not the topic.

## Step 5. Formats

Pick two or three repeatable formats from `library/formats.md`. A format is a show: same shape each time, new subject each time. Paddy Galloway: when one works, run it till it stops working. Colin and Samir's guests say the same: finding a format is the path to consistency.

Each chosen format needs one real example with numbers from the swipe file.

## Step 6. The plan

One pillar piece a week, cut into smaller pieces. Gary Vaynerchuk's model.

| Slot | What | From |
|---|---|---|
| Pillar | One YouTube video | the week's build or breakdown |
| Cut 1 to 3 | Shorts or Reels | the best moments |
| Carousel | The steps, complete | zero-click, Amanda Natividad |
| X | One thread or 3 posts | the lesson and the proof |
| LinkedIn | One story | what broke and what he learned |

80% of pieces serve the one viewer. 20% are tests. (Galloway)

Fit the plan to what he said he can make in Step 1. A plan he cannot keep is worse than a small one he can. His known risk is starting many things and shipping few.

## Step 7. Check each idea before it goes to packaging

- Which of Jonah Berger's six share drivers does it have? Under two, rework.
- Does it fit Core, Casual and New viewers? (Galloway)
- Would someone outside the craft understand the title? (the Heath brothers' curse of knowledge)
- Can he make it with what he has this week?
- Guess out of 10, written down.

## Output

1. The one viewer, one line.
2. Pillars, each with its evidence mark.
3. Formats, each with a real example and its score.
4. Ten ranked video ideas. For each: topic, format, share drivers, evidence mark, guess out of 10.
5. A one-week plan in the table above.
6. What is still a GUESS, and the cheapest test for each.

Hand the top idea to `story-packaging`.
