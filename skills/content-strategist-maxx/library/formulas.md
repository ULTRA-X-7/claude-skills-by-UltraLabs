# Formulas from data

Reverse engineered from 1,904 real YouTube videos on 1,078 channels, pulled on 2026-11-14 with `tools/smallwins.py --json-all`. 70 searches across the user's three niches: AI and tech, gaming, infotainment.

## How it was measured

- Score = views divided by the channel's subscribers.
- Three sizes: small (under 100k subscribers, 438 videos), medium (100k to 1M, 716), big (over 1M, 750).
- Inside each size, the top third by score are winners and the bottom third are losers. So a small channel is only compared with small channels.
- Each title trait is counted in both groups. The gap is what matters. A trait that winners and losers share equally tells nothing.

## What the numbers say across all sizes

Three patterns hold in small, medium and big alike.

| Title trait | Small W / L | Medium W / L | Big W / L | Reading |
|---|---|---|---|---|
| Names a tool or brand | 16% / 34% | 16% / 44% | 16% / 29% | Losers name the tool far more |
| Has tutorial, course, guide, beginner | 5% / 22% | 11% / 24% | 8% / 19% | Losers |
| Has a number | 38% / 49% | 38% / 49% | 31% / 38% | Losers, mildly |
| Long title, over 70 characters | 8% / 13% | 11% / 16% | 12% / 19% | Losers |
| Has "Explained" | 27% / 16% | 25% / 9% | 9% / 9% | Winners on small and medium |
| Short title, under 40 characters | 30% / 26% | 26% / 21% | 36% / 23% | Winners, most on big |

Median title length: winners 45 to 47 characters, losers 51 to 53, at every size.

What it means in plain words: a video sold as a tool lesson ("Master Claude in 1 Hour", "Cursor AI Tutorial for Beginners") gets fewer views for its channel size than a video sold as an idea ("How AI works, Explained with Mushrooms"). Tool lessons are found by search and trickle. Idea videos get pushed to strangers.

This does not mean tutorials are bad. They bring steady search views and the right viewers. It means they rarely break out.

## Formula for AI and tech (176 winners, 422 losers)

Winners more often: a short title (28% against 18%), a stated length of time (20% against 10%), the word "Explained" (17% against 8%), a question (13% against 8%).
Losers more often: a tool name (44% against 29%), a number (55% against 46%), pipes and hashtags (19% against 11%).

Formula: [one idea or question a curious person has] + [Explained / in N minutes], under 50 characters, no tool name leading the title.

Real winners:
- "How AI works, Explained with Mushrooms!" 268x, 2,310 subs
- "Every PC Build Tier Explained" 156x, 4,460 subs
- "AI Simply Explained In 12 Minutes" 54x, 6,150 subs
- "What 6 months of AI coding did to my dev team" 52x, 12,400 subs
- "MIT Explains the 12 Possible Endings for AI" 35x, 471,000 subs
- "Generative AI in a Nutshell" 24x, 161,000 subs
- "How do computers read code?" 20x, 176,000 subs
- "AI Agents, Clearly Explained" 2.9x, 1,950,000 subs

When a tool name does win, the title is tiny and plain: "What is Claude Code?" 21.8x.

## Formula for gaming (124 winners, 65 losers)

Winners more often: start with I, My or We (20% against 11%), name an AI tool or a known game (33% against 20%).
Losers more often: a question mark (20% against 3%), brackets, "How" at the start.

Formula: I [did a strange thing] with [AI or a game people know]... ([short verdict]). A statement, never a question.

Real winners:
- "I Forced 5 AIs to Work Together...(it was bad)" 31.7x, 115,000 subs
- "I Forced 10 AIs to play Among Us...(it was crazy)" 16.9x, same channel
- "I Made a Game Using ChatGPT" 15.7x, 206,000 subs
- "How To Make An ENTIRE Roblox Game With AI" 140.6x, 5,880 subs
- "Running Minecraft Until It Beats Itself" 86.4x, 95,500 subs
- "An AI Joined My Minecraft World... It Was Terrifying" 3.7x, 3,040,000 subs
- "The Game That Broke Me - A SOMA Video Essay" 212x, 17,000 subs

AI meeting gaming wins at every channel size. This is the third separate pull that shows it.

## Formula for infotainment (307 winners, 120 losers)

Losers more often: start with "How" (22% against 7%), a question mark (22% against 9%), pipes and hashtags (29% against 17%).
Winners more often: a dark or negative word (14% against 8%).

Formula: a noun phrase that names the whole subject. "History of X." "Every X Explained in N Minutes." "What Happened to X." "The Dark Side of X." Not "How does X work?"

Real winners:
- "History of the Internet" 870x, 5,170 subs
- "Horrors of the North Korea Internet Iceberg" 509x, 3,440 subs
- "Every MCU Cosmic Entity Explained Within 8 Minutes" 377x, 2,030 subs
- "What Happened to Nerf?" 359x, 2,990 subs
- "Every Real-Life Glitch Explained in 11 Minutes" 30x, 208,000 subs
- "The Darkside Of Dubai - What They Don't Tell You" 56.6x, 104,000 subs
- "history of the entire world, i guess" 33x, 5,570,000 subs

"What Happened to X?" is the one question shape that wins. It is a story promise, not a quiz.

## Thumbnails: what the winners and losers look like

Looked at 60 thumbnails on 2026-11-14: the 15 top winners and 15 bottom losers for small channels, and the same for medium. Plus 48 small-channel wins the day before.

Losers. 11 of 15 small losers and 13 of 15 medium losers share one look: a smiling presenter on one side, a tool logo, and big bright words like "FULL COURSE", "12 TIPS", "Master X in 1 Hour". It is the standard AI tutorial thumbnail. Everyone uses it, so nobody stands out.

Winners. Almost none use that look. They show the subject itself:
- a hand drawing or stick figures ("Generative AI in a Nutshell", the mushroom video, "What is electricity?")
- a diagram, chart or map ("WE'RE HERE" on a curve, a network sketch)
- a grid of every item, for "Every X" videos
- one strong photo or film still, for stories
- a split screen with model names, for AI against AI
- few words or none

Care needed: most losers in this sample are AI tutorials and most winners are explainers, so the look and the topic are tangled. But inside AI alone, the top winners are also drawings, not presenter and logo. Treat "avoid the presenter plus logo plus big text template" as a strong lead from 60 thumbnails, not a law.

For the user this is good news. He is a designer and motion artist. Drawn explainers, diagrams and clean splits are his skills, and they are the look that wins.

## Length

Median winner length is 14 to 22 minutes at every size and niche. Small-channel winners are a little shorter than small-channel losers (14 against 21 minutes), because the losers include many multi-hour courses. Medium and big winners run a little longer than losers.

## The working rules

1. Sell the idea, not the tool. Tool name late or not at all.
2. Under 50 characters.
3. "Explained", "Every", "Entire", "History of", "What Happened to" for AI, tech and infotainment.
4. "I [did strange thing] with AI" for gaming. Statement, not question.
5. Say the length when it is short: "in 12 minutes".
6. No pipes, no hashtags, no keyword stuffing.
7. Thumbnail shows the subject, drawn or real. Not presenter plus logo plus "FULL COURSE".
8. 12 to 20 minutes for the main video.

## Limits, read before trusting

- Views are lifetime totals. Old videos have had more time. Upload dates were not pulled.
- Subscriber counts are today's.
- Search results lean toward what YouTube already ranks.
- The big-channel loser group is full of news and institution channels with huge subscriber counts. That skews the big tier.
- A few music uploads slipped into the infotainment pull.
- Traits were counted by simple text rules, so some titles are miscounted.
- This shows what goes with winning. It does not prove what causes it.
- The user's own results, once logged in `swipe.md`, outrank all of this.
