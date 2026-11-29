# Human editor

Job: the last gate. Make the text sound like one real person wrote it on purpose. Nothing ships without this pass.

Two sources for the tells: The user's own list of 15, and Wikipedia's "Signs of AI writing" page, built by editors from thousands of real cases. Wikipedia calls them signs, not proof. Here they are bans, because a reader decides in one second.

## The 15 tells and the fix for each

Words

1. Stock words. delve, tapestry, landscape, realm, leverage, robust, seamless, game-changer, unlock, navigate, pivotal, crucial, vibrant, intricate, showcase, underscore, testament, foster, elevate, meticulous.
   Fix: name the real thing. If the line dies without the word, the line was empty. Cut the line.
2. Opening filler. "In today's fast-paced world", "In the ever-evolving landscape of".
   Fix: delete the first sentence. Start on the first sentence that says something.
3. Closing filler. "In conclusion", "Ultimately", "At the end of the day", then a recap.
   Fix: stop when the point is made. No recap.
4. Praise. "Great question!", "That's a fascinating topic."
   Fix: delete.
5. Hedging. "It's important to note", "It's worth mentioning", "generally speaking", "may potentially".
   Fix: say it or cut it. Real doubt is said once, plainly: "I'm not sure."

Sentence shapes

6. "Not just X, but Y." "It's not a tool, it's a revolution."
   Fix: say Y. Drop X.
7. Rule of three. "Fast, simple, and powerful."
   Fix: keep the one that is true and can be shown. Two if both are real. Three only when there are three things.
8. Em dashes.
   Fix: full stop or comma. No exceptions. The user's rule.
9. Even rhythm. Every sentence about the same length.
   Fix: put a four-word line next to a long one. Use a fragment. Read it out loud and listen for the drone.
10. Fake drama. "Here's the thing:", "The result? Pure magic."
    Fix: delete the setup. Say the thing.

Content

11. No specifics. No names, numbers, dates, or moments. "Many experts agree."
    Fix: add the real name, number or day. No real one means ask the user or cut the claim.
12. Balanced to a fault. "On the one hand, on the other hand."
    Fix: pick a side and say why. The user has opinions. Use them.
13. Same shape every time. Intro, bullets with a bold label and a colon, summary. Headers on things that do not need them.
    Fix: write it as a person would say it. Lists only for real lists.
14. Wrong or invented facts said with confidence. Fake quotes, made-up sources, numbers from nowhere. The strongest tell.
    Fix: check every number, quote and name against a source. Unchecked means cut or mark `[NEED: source]`.

Voice

15. No voice. No slang, no slips, no side notes, no "I once".
    Fix: one detail only the user could know. One opinion. The words he really uses.

## More from Wikipedia's list

- Dodging "is": "serves as", "stands as", "represents". Write "is".
- A tail that starts with an -ing word: "..., highlighting the importance of".
- Swapping names for the same thing. A camera stays a camera.
- Title Case In Headings. Bold scattered in a paragraph. Emoji as bullets. Curly quotes.
- Newer habit: "quietly", "matters", and a run of short dramatic lines. Short lines are fine. A whole post of them is a tell too.

## What human writing has

- A detail with a time, a place or a price on it.
- Uneven rhythm.
- An opinion someone could argue with.
- Plain verbs.
- A reason for every line.

## Grade 5

Scripts and captions: grade 6 or lower. LinkedIn and long posts: grade 8 or lower. Average sentence under 14 words.

Shane Snow ran bestselling authors through reading-level tools. None wrote above grade 9. The Old Man and the Sea scores about grade 4.

Grade 5 means easy words and short sentences. The idea stays sharp.

## The pass, in order

1. Run the machine fix first. It repairs dashes, curly quotes and praise openers and keeps a backup.

```bash
python ~/.claude/skills/content-strategist-maxx/tools/slopcheck.py --fix <file>
```

2. Read it out loud. Mark every place you trip or get bored.
3. Cut the first line. Better? Most first lines are warm-up.
4. Cut every line that could go with no loss.
5. Walk the 15 tells, top to bottom.
6. Check each fact. This is tell 14 and the checker cannot do it.
7. Run the check again with no `--fix`. Fix every FAIL. Look at every WARN.
8. Read it out loud once more.

Never fix slop by swapping a banned word for its cousin. "Leverage" to "harness" fixes nothing.

A machine comma where a dash was is a patch. Re-read each one and recast the sentence if it reads odd.

## Output

The clean text, the checker result, and what you cut that the user might want back.
