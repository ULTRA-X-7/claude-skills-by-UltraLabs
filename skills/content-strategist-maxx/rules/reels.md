# Reels and Shorts

Job: one short vertical video, start to end. The idea, the first 3 seconds, the script, the cover, the caption. The user posts Reels on Instagram in tech and AI, in Hindi and English.

## What is known, and how well

Instagram has no public search to pull data from. So this file is honest about its three sources.

1. Instagram's own words. (high)
2. YouTube Shorts from tech and AI channels, pulled with `tools/shorthooks.py` and `tools/outliers.py --shorts`. Shorts and Reels are the same shape, and many creators post the same file to both. Still a stand-in. (medium)
3. The user's own Reel numbers. Empty today. This becomes the best source once ten Reels are logged. (none yet)

## What Instagram says

- Adam Mosseri, January 2025: "The top three signals that matter most for ranking are watch time, likes and sends." Watch "average watch time, likes per reach, and sends per reach". (high)
- "Likes are slightly more important for connected content, and sends are slightly more important for unconnected content." Unconnected means people who do not follow you. A new account lives on sends. (high)
- Original work. Instagram's creator blog, 30 April 2026: accounts that mostly re-upload other people's work lose recommendations. Adding a border, a watermark, subtitles or a credit does not make it original. Real edits that add something can. (high)
- No TikTok or other watermarks. (medium, many reports)
- Reels up to 3 minutes can be recommended, per reports of an Instagram statement. Not found in Instagram's own pages this session. (low)
- Reported from Metricool's 2026 study: average Reel watch time is about 8.5 seconds. If true, most viewers leave before second 10. Not checked at the source. (low)

What follows from the high-confidence lines: make something one person would send to one friend, make it yours, and win the first seconds.

## The send test

Before writing, answer in one line: who sends this, to whom, and what do they type with it?

- "Bhai try this prompt." Useful.
- "This is so you." It names a feeling.
- "Did you know this?" A surprise.
- "We need this." A tool or trick.

No answer means no Reel yet. Jonah Berger's drivers say the same thing: practical value and social currency are what get passed on.

## The first 3 seconds

Three layers at once, all saying one thing.

- Picture: the result, the object, or the screen, already moving. Never a face warming up.
- Text on screen: 3 to 6 words. Many watch with sound off.
- Voice: the first line.

Real opening lines from top Shorts, with their scores, are in `library/hooks-real.md`. Use that file, not memory. The shapes that show up most in tech and AI:

- A belief, then the break. "I always thought computers were better at math than people, until I tried to add 0.1 to 0.2." (Fireship, 6.7x its channel's normal)
- A childhood fact that was wrong. "In kindergarten they taught us that the primary colors were red, blue and yellow. But that was a lie." (Fireship, 2.8x)
- A fast list with dates. "1990, HTML is invented. 94, CSS." (Fireship, 4.0x)

Rules for the opening:

- No greeting, no name, no "in this video".
- The topic is clear by second 2.
- The first payoff lands by second 4 to 6.
- One subject, one question.

## Shapes that win in tech and AI Shorts

From the Shorts tabs of 12 channels, top titles against each channel's own normal. (DATA, 2026-11-14)

| Shape | Real example | Score |
|---|---|---|
| A question about everyday tech | "Why do computers suck at math?" Fireship | 6.7x |
| A small fact with a twist | "USB Colors have meanings?" Linus Tech Tips | 13.6x |
| Mistake and fix | "I Spilled Liquid on my PC...now what?" Linus Tech Tips | 22.4x |
| The right way to do a common thing | "Correct Way to Apply Thermal Paste" Linus Tech Tips | 12.0x |
| Cheap against costly | "$10 vs $1,000 Air Purifier" Mrwhosetheboss | 10.2x |
| The most extreme one | "LOUDEST Whistle In The World" Mrwhosetheboss | 13.8x |
| "This" plus a strange object | "This Product Shouldn't Exist" MKBHD | 5.6x |
| AI did something it should not | "I Accidentally Turned Claude Into a Hacker..." NetworkChuck | 13.4x |
| A trick on AI | "You can HACK AI with EMOJIS" NetworkChuck | 7.9x |
| New model, one clear verdict | "Gemini 3 is Ridiculously Good at Web Design!" The AI Advantage | 17.4x |
| One feature in a stated time | "ChatGPT Dots Explained in 1 Minute" The AI Advantage | 5.8x |
| A physical test | "Can you swim in shade balls?" Veritasium | 13.9x |

For the user, the ones he can make at a desk with a screen: the question, the small fact, the trick on AI, the AI mishap, the new model verdict, one feature in one minute.

## The "if you" explainer (Zack D. Films, DATA)

4,216 Shorts, median 14M views. Top 100 (71M to 255M) measured on 2026-11-22, 93 with video; full teardown in `library/refs/zackdfilms/TEARDOWN.md`.
- **Topic: a body, a weapon or a danger the viewer can feel.** Body or injury is 35% of his top 100 vs 11% of his bottom 300; guns 17% vs 7%; survival 10% vs 2%.
- **Line 1, two families.** "If you / When you..." puts the viewer in the scene (60% of winners). Or start at the worst moment: "The cow knocked him into a pile of manure, snapping his hip" (38%). Winners almost never open on a name, a date or a label (2%, vs 50% of low Shorts).
- First word at 0.1 s. Frame 0 already shows the body or the weapon in danger (56% of winners), with the caption on screen.
- By 5 s the wrong belief ("most people think..."); "but" early; "actually" (29% of winners vs 7%). Then cause and effect, never "and then".
- 30 s (middle half 27 to 35), about 80 words, 166 words a minute. Stop on the last fact: 0 of 92 winners have an outro or CTA.
- A picture for every noun; go inside the thing. Captions of 1 to 3 words.
- Few cuts, constant motion: winners cut 6.6 times a minute and sit nearly still 8% of the time; low Shorts cut 13 times and sit still 19%.
- Titles barely matter on Shorts (every title trait within 0.86x to 1.21x of the median); topic and the first second do.
For the user: the same skeleton on tech that happens to the viewer ("If you paste your password into ChatGPT...").

## Indian creators who post Reels first

Instagram shows nothing without a login, so their Shorts were read instead. Most post the same vertical video to both. Pulled 2026-11-15: top 7 Shorts each for Varun Mayya, Ishan Sharma, Tech Burner, Vaibhav Sisinty and Dhruv Rathee, against each channel's own normal. Captions came back for only 13 of 35. Hindi captions were mostly missing. Raw: `data/pull3/reels-creators-a.md`.

Opening lines that were read:

| Creator | Score | First words | Shape |
|---|---|---|---|
| Ishan Sharma | 208x, 10M | "Have you ever wondered why when millions of people all over the country watch an IPL match live on a streaming platform, it rarely crashes?" | An everyday Indian moment, turned into a tech question |
| Varun Mayya | 81x, 7.7M | "You've probably seen this clip of Speed streaming from a helicopter over the ocean in Antigua with zero lag and perfect quality." | A viral clip the viewer has seen, then how it works |
| Ishan Sharma | 79x, 3.8M | "This is just a reminder that you can no longer trust anything you see on social media." | A warning about the viewer's own feed |
| Varun Mayya | 9.6x | "Breaking news. Jensen Huang just resigned as CEO of NVIDIA effective immediately." | News, said flat |
| Varun Mayya | 7.0x | "This Indian company is building the Tesla of electric bikes." | Indian pride plus a known brand |
| Varun Mayya | 5.9x | "How much does this cost?" "$4,699." "Wow, this is NVIDIA DGX Spark." | A price, as dialogue, before the product is named |
| Varun Mayya | 5.4x | "This one person saved the internet from one of the worst cyber attacks in history, all because he noticed his computer was 0.5 seconds slower." | One hero, one tiny detail |
| Vaibhav Sisinty | 5.8x | "This Indian man found 25 hidden land plots using AI in his village in Uttar Pradesh." | An ordinary Indian, AI, a concrete result |

Titles that scored, where no captions came: "This Indian Startup Did What the US & China Navy COULDN'T!" 20.5x (Vaibhav Sisinty). "Don't Buy the New iPhone Duo!" 23M and "Indian Media will NEVER show you this!" 18M (Dhruv Rathee).

What this adds for the user:

- The India frame works. IPL, an Indian startup, a village in Uttar Pradesh. A global AI story told through an Indian example is these creators' strongest move, and it is his home ground.
- Start from what the viewer already saw. A viral clip, a match, a news item. Then explain the tech under it. That is infotainment in 40 seconds.
- A price or an odd number in the first line: $4,699, 0.5 seconds, 25 plots.
- One person as the hero. Not "AI can find land" but "this man found 25 plots".

Weak: 13 hooks. Hindi lines are missing because captions were. For real Reel numbers the user needs to sign in to Instagram in the browser pane himself, or paste Reel links.

## The script

Format: SAY, SHOW, TEXT. One row per beat.

1. 0 to 3s: the hook. All three layers.
2. 3 to 6s: the first payoff or proof. Do the thing. Do not describe it.
3. Middle: two or three beats joined by "but" or "therefore". A new picture every 2 to 4 seconds.
4. End: the answer to the exact question the hook opened.
5. Last line: a loop back to the first frame, or one ask. Never both. "Send this to the friend who still..." fits the send signal.

Length: 20 to 45 seconds for one idea. Up to 90 only if every second earns it. About 2.5 to 3.3 words a second, the pace of the fast Shorts in the data.

Hindi and English: write the way he speaks, mixing the two as he would in a chat. Tech words stay in English. On-screen text in the language of the viewer he wants. Test both.

## Cover and caption

- Cover: 3 to 5 words that name the topic, readable in the profile grid's square crop. Small-channel winners use text to say what the video is.
- Caption line 1 does the work. The rest sits behind "more".
- Keep the lesson in the video. Put the prompt, the steps or the link in the caption, so there is a reason to save.
- 3 to 5 plain tags at the end at most. No tag walls.

## Comment keyword (post a piece twice)

For a motion-graphics or design piece, post it twice, days apart (DATA from one account, divyansh.fx_, 44 Reels; `library/motion-teardowns.md` 3b):
1. **Full screen**, edge to edge. This one gets reach (his top: 496K views, but only 0.06 comments per 100 views).
2. **The piece small at top, the work file under it** (for the user: the Fusion node graph or the Resolve timeline), with on-screen text `comment "<one word>" and I'll DM you the file`. This one gets comments: 2.5 to 6.5 per 100 views. Each comment is a person in the DMs.
- The keyword must be on screen, not only in the caption.
- Only promise a file that exists and can really be sent, every time. An auto-DM tool (for example ManyChat) is needed past a few dozen comments: `[NEED: The user picks a tool]`.
- Comments are a lead list, not a growth number. Log both views and comments in `library/swipe.md`.

## Reels that bring clients (SEEN, two motion designers)

Two ways to turn a portfolio Reel into work. Pick one per post:
- **Comment keyword** (above, divyansh.fx_): many comments, leads arrive in DMs.
- **Self-ad story** (kreatively.ke, 859K, 70x his median): the Reel shows the client's own path to hiring you, in UI they know (search, profile, work, book, done). Hook names their problem: "Still looking for ...?" CTA: link in bio.
- **Spec ad for a brand people use, tagged** (kreatively.ke, 11 of 23 posts): portfolio and cold outreach in one. Say "concept" in the caption.
Recipe for the last two: `library/motion-styles.md` style 10.

## Numbers to log, every Reel

In `library/swipe.md`: date, first line, shape, length, guess out of 10. After 7 days: views, reach, average watch time, likes per reach, sends per reach, saves, follows. Sends per reach is the one to watch for growth.

## Trial Reels

Instagram lets a Reel be shown to non-followers first. Use it to test two openings on the same video. Change the first 3 seconds only. (feature is real, best practice is GUESS)

## Do not

- Repost a clip with another app's watermark.
- Re-upload someone else's video with a border or subtitles.
- Open on a logo, a greeting or a slow zoom.
- Promise in the cover what the Reel does not show.
- Use AI voice and stock clips with no hand of his own in it. He hates slop, and Instagram says it now favors original, human work.

## Output

1. The send test answer.
2. Three openings: picture, text, voice. Safe, bold, wild.
3. The script table with a word count and seconds.
4. Cover words.
5. Caption.
6. Guess out of 10, and the one thing to test.
