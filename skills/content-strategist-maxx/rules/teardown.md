# Video teardown

Job: The user sends a link. Work out why that video got its views, and turn it into ideas he can make. A teardown ends in a plan, not in praise.

## Step 1. Pull the facts

```bash
python ~/.claude/skills/content-strategist-maxx/tools/teardown.py "<link>" --comments
```

The tool gives: views, views per subscriber, score against the channel's own normal, age and views a day, length, likes and comments as a share of views, title traits, chapters, tags, the first 75 seconds of what is said, word pace, and the most liked comments.

Then open the link in the browser and look at two things the tool cannot read: the thumbnail, and the first 5 seconds of picture.

YouTube videos and Shorts work fully. Instagram Reels often need a login, so the tool may return little. Then ask the user for a screen recording or the numbers he can see, and do Steps 3 to 6 by eye.

For a batch of videos in one niche, use `tools/deepread.py` on a pull file. It labels winners and losers, then reads openings, chapters and top comments of the winners. Top comments are the best evidence of why people cared: they quote, joke, thank or argue. Ignore comments that are the same product name pasted by bots.

## Step 2. Was it really a win?

Decide before explaining anything. Explaining a normal video as if it were a hit teaches the wrong lesson.

- Against the channel's normal: over 2x is a win, over 5x is a breakout.
- Views per subscriber: on a channel under 100k, over 5x means strangers found it.
- Views a day against age: still climbing, or old and flat?
- If it is normal for that channel, say so. The channel is the reason, not the video.

## Step 3. Find the cause, in this order

Most of the answer sits in the first two. Check them first.

1. Topic. Was this a thing many people already wanted? A launch, a trend, a fear, a known name. Check the date against what was happening. Swipe file lesson one: topic beats frame.
2. Title and thumbnail. Run the title against `library/formulas.md` and `library/titles.md`. Name the frame. Say what question the pair opens. Note what the thumbnail shows that the title does not.
3. The first 30 seconds. From the transcript: the first line, when the promise is confirmed, when the first new question opens, words a second. Name the hook shape from `library/hooks.md`.
4. Structure. Count the chapters and their length. Name the shape from `library/story.md`. Find where new questions open.
5. Format. Which of the proven formats in `library/formats.md` is it? Is it a repeatable show?
6. Share reason. Which of Berger's six drivers does it have? What do the top comments react to? Comments show what people felt.
7. Luck and timing. Say honestly what cannot be known: retention, click rate, how much YouTube tested it.

## Step 4. Separate the three kinds of cause

- Copyable: the format, the title frame, the hook shape, the structure, the thumbnail idea.
- Not copyable: that creator's fame, access, budget, or a moment that has passed.
- Unknown: anything that needs private numbers.

Mark each line DATA (from the tool or the libraries), SEEN (looked at it), or GUESS.

## Step 5. Turn it into the user's version

Three ideas in his niches (AI, tech, gaming, infotainment), each with:

- the format kept, the subject changed
- a title in the same frame, his words
- the hook in the same shape, his material
- what he needs to make it, and whether he has it
- a guess out of 10

Never copy the script, the wording or the art. Learn why it works and build an original.

## Step 6. Save it

Add one row to `library/swipe.md` under outliers: date, channel, title, views, score, frame. Add one line under the row saying the main cause. Ten teardowns make a pattern. One is a story.

## Output

1. Verdict: win or not, with the two scores.
2. The main cause in one sentence.
3. The seven checks, one or two lines each, marked DATA, SEEN or GUESS.
4. Copyable, not copyable, unknown.
5. Three ideas for the user.
6. The row added to the swipe file.

## A worked example

"How AI works, Explained with Mushrooms!" from a channel with 2,310 subscribers. 619,577 views in 41 days. 268x its subscribers and 598x the channel's normal. (DATA)

- Topic: how ChatGPT works. A question millions have. (DATA: tags and title)
- Title: an idea plus "Explained" plus one odd object. Matches the AI formula. (DATA)
- First 30 seconds: starts with "You type a question into ChatGPT and you press send." Names what most people believe. Says it is wrong at 12 seconds. Asks the real question at 20 seconds. Promises "one picture in your head" at 22 seconds. 3.3 words a second. (DATA)
- Structure: 26 chapters in 14 and a half minutes, about 33 seconds each. Each chapter title is a small question or claim. (DATA)
- Format: N2, AI explained so a child gets it. One metaphor carried the whole way. (DATA)
- Share reason: practical value and social currency. The top comment is a joke about the metaphor itself, so the metaphor is what people repeat. (DATA)
- Copyable: one everyday object as the picture, short chapters, the believe-wrong-question opening. Not copyable: nothing here needed fame or money. That is why it matters for a small channel.
