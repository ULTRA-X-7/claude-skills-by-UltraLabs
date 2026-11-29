# Playbook: infotainment

The seven channels the user named: Johnny Harris, Vox, Ali Abdaal, Think School, Veritasium, fern, Cleo Abram. Pulled 2026-11-15 with `tools/shorthooks.py --long`: each channel's top 12 of its last 200 videos against its own median, with the first 20 seconds said. 84 videos, openings read on 73. Think School gave captions on only 3 of 12. Raw: `data/pull3/infotainment-channels.md`.

Second pass, same day: the top 4 videos of each channel were read closely with `tools/deep_channels.py`: chapters, upload date and the five most liked comments. 28 videos. Raw: `data/deep/infotainment-channels.digest.md`. The section "Why viewers care, from their own comments" below comes from that.

## Seven channels, seven recipes

### Johnny Harris: the investigation

Top: "Why People Think The Government Killed JFK" 17M, 5.0x. "The 'Deep State' Explained" 14M. "The REAL Reason McDonalds Ice Cream Machines Are Always Broken" 13M. "Why Switzerland Has 374,142 Bunkers (and likely more)" 9.6M.

- Titles: "Why...", "The REAL Reason...", "..., Mapped", "..., Explained". A big question the viewer has half heard about.
- Opens cold on archive sound or a scene, before he speaks: "The president's car is now turning on to Elm Street..." then a gunshot. Or a date: "It's 1991 and the Soviet Union is fracturing."
- Or a confession: "Okay. So I've been investigating something for a long time. Probably deeper than I've gone on any other video."
- The sauce: he is on a hunt and takes the viewer along. Maps and documents are shown as evidence, so the viewer feels they are finding it out with him. (GUESS from openings and titles)

### fern: the true crime documentary

Top: "Mapping the Trump Shooting" 22M, 5.2x. "The Kids Who Hacked The CIA" 20M. "The Hunt for the King of the Dark Web" 16M. "The Only Nazi Hitler Feared" 12M.

- Titles: a person and a deed. "The Kids Who...", "The Hunt for...", "The Only X that Y Feared".
- Opens on a date, a place and one person, in present tense. 6 of the 9 read:
  - "It's October 2015, a chilly day in autumn. John Brennan receives a weird phone call."
  - "On the morning of July 5th, 2017, a man sits in front of his laptop in his villa in Bangkok."
  - "Lincoln, Montana, 1996. This cabin is the chosen home of..."
- The sauce: a film scene in the first line. Present tense puts the viewer in the room. The name of the main person is held back for a few seconds. (DATA: openings. The reason is a GUESS.)

### Veritasium: the object and the wrong belief

Top: "Why Are 96,000,000 Black Balls on This Reservoir?" 112M, 10.2x. "The Closest Thing We Have to Alien Technology" 66M. "The Simplest Math Problem No One Can Solve" 46M. "The Man Who Accidentally Killed The Most People In History" 43M.

- Titles: one strange fact with an exact number, or a superlative about one thing.
- Opens by showing the thing and naming it. "These are shade balls." "This is a microchip." "This is aerogel."
- Then breaks what the viewer thinks: "And contrary to what you may have heard, their main purpose is not to reduce evaporation. So what are they really for?"
- The sauce: object, wrong belief, real question, all inside 15 seconds. The viewer's own belief becomes the stake. (DATA)

### Cleo Abram: the wonder trip

Top: "What If You Just Keep Digging?" 13M, 6.2x. "The Shoe That Broke Running" 11M. "The Sun Is Weirder Than You Think" 10M. "What's Hidden Under Antarctica?" 10M.

- Titles: "What If...", "X Is Weirder Than You Think", "What's Hidden Under...", "What's Really Happening At...".
- Opens on location, holding the thing, with a size comparison: "That hole is deeper than the deepest part of the ocean. It's deeper than Mount Everest is tall." "That right there is the toe bone from a baby dinosaur!"
- Several start with one word: "Ready?"
- The sauce: she is there, and she is excited. Optimism about science is the feeling she sells. The viewer borrows her access. (DATA: openings. Feeling is a GUESS.)

### Vox: the small fact that opens a big story

Top (recent, a smaller channel now): "How a Super El Nino affects the global climate" 1.5M, 20.5x. "Can there ever really be 'one China'?" 1M. "2025, in 8 minutes" 655k.

- Opens on one small, checkable thing: "Take a look at Taiwan's passport covers through the years." "435. That's how many people are in the House of Representatives."
- The sauce: start tiny and concrete, then widen. Harry Dry's rule: can I picture it? (DATA, EXPERT)

### Ali Abdaal: evidence-based self help

Top: "How To Actually Achieve Your Goals in 2026 (Evidence-Based)" 3.7M, 10.2x. "How to Study for Exams - An Evidence-Based Masterclass" 3.2M. "9 Things I Wish I Knew When I Started YouTube" 1.9M. "If I Wanted to Be a Millionaire Before 30, I'd Do This" 2.2M.

- Titles carry the whole load: a goal the viewer has, a number, the year, and "(Evidence-Based)" or "Actually".
- Openings are plain: "hey friends welcome back to the channel". This works for him because the audience knows him. A new channel cannot open this way. (DATA)
- The sauce: trust. He is a doctor, he cites studies, and the title promises a tested answer to a personal goal. (GUESS)

### Think School: the business case, for India

Top: "$15 Trillion Money-Making Machine / How BlackRock Became Too Powerful" 5.5M, 7.2x. "The Dirty AI lie: How the GREATEST bet in human history started to crack" 3.6M. "India's Biggest Economic Threat / Why Jaishankar Is Warning Every Indian" 2.8M.

- Titles are two parts: a punchy claim, then a "How" or "Why" line. A huge number or a threat up front. Often India in the title.
- Opens with a clip of a famous person saying something alarming, then: "Ladies and gentlemen, last week..."
- The sauce: big money and national stakes, made personal to Indian viewers. Proof that this style works for the user's home audience. Two of the top nine are about AI. (DATA: titles. Captions were thin here.)

### Zack D. Films: the 30-second "if you" explainer (Shorts)

4,216 Shorts, median 14M views, 82 billion in total. Puts you inside a small danger in line 1, shows the inside of things with a 3D camera that never stops, and ends on the answer. Rules in `rules/reels.md` ("if you" explainer); measured teardown, first-frame grids and boards in `library/refs/zackdfilms/`.

## Why viewers care, from their own comments

All DATA: the most liked comments on each channel's top videos.

Johnny Harris. People who lived the story show up.
- On the Bosnia video, 29,000 likes: "I lived in Bosnia during this war. Lost two uncles." A Dutch soldier and another survivor follow. The video becomes a place for witnesses.
- On the McDonald's video, 48,000 likes: "I hope this goes ultra viral because I feel like that's the only way things could change for the better." Sharing it feels like doing something.
- 22,000 likes: "I never thought I'd watch a 30 min vid about McDonald's ice cream but I'm here for it." A small everyday mystery, taken seriously, is the hook.
- Chapters follow an investigation: the meme, the official explanation, the competitors, the supplier, the profit model.

fern. The craft is the thing praised.
- 44,000 likes: "People really tend to focus on the graphics... I just want to point out, this is incredibly well written."
- 15,000 likes: "Netflix would easily have made 3 or 4 one hour episodes and you covered it brilliantly in under 19 minutes." Density is the gift.
- 48,000 likes: "'Our animations are made by humans.' Absolutely beautiful." Viewers reward human-made work and say so.
- 81,000 likes on the speed of "Mapping the Trump Shooting", out three days after the event. Being first with a quality explainer.

Veritasium. Jokes, insiders and one honest line about YouTube.
- 75,000 likes on a three-line joke that sums the chip video up as melting rock and writing runes on it. A video that can be retold in one funny line travels.
- 65,000 likes: "I'm an ASML engineer... Seeing this video in my feed made me extremely happy." People inside the subject feel seen and vouch for it.
- 43,000 likes: "Alright I finally watched it, YouTube, are you happy?!" The title and thumbnail were shown so often that people gave in. A strong package keeps being offered.

Cleo Abram. The feeling is the product.
- 5,300 likes: "Seeing Cleo get really excited about science makes me wish I had science teachers like her."
- 11,000 likes: "Is it just me or is Cleo the PEAK combination of entertainment and education?"
- 9,700 likes praising the graphics team.
- Every chapter is a question: "What happens when I start digging?" "What's inside a crevasse?" The viewer always knows what they are waiting for, which is George Blackman's rule.

Ali Abdaal. Viewers take notes for each other.
- The top comments are summaries of the video, typed out by viewers, with 1,300 to 2,800 likes each. That is saving and sharing made visible.
- 3,500 likes: "As a broke student I want to say THANK YOU Ali!" Free help that feels paid-for.
- Chapters are a numbered list. Colin and Samir quote him: most YouTube videos are "title, thumbnail, list".

Think School. One line worth repeating, and an Indian argument.
- 1,100 likes: "A cyclist is bad for the economy and a sick person is good for the economy. This hits hard." Viewers quote the sharpest line back.
- 3,600 likes: "Bro researching AI bubble content using AI." This audience is quick to tease.
- Comments argue about India directly: corruption, policy, what a minister really said. The national frame pulls debate.

Vox. Trust in the old style.
- 3,500 likes: "Finally feels like we're getting the Vox content we used to get."
- Its sponsored video drew mockery for being an advert. Partner content costs trust.

What this adds up to:

1. Viewers share when the video lets them say something about themselves: I lived this, I work in this, I learned this.
2. A line or joke that sums the whole video up gets repeated. Write one on purpose.
3. Human craft is noticed and rewarded. So is speed on a big event.
4. Useful videos get summarized in the comments. Make that easy: number the points.
5. Excitement is contagious. Nobody praised a neutral narrator.

## What all seven share

1. The first words are a scene, an object or a number. Never a greeting, except Ali Abdaal, who has the trust to spend.
2. A wrong belief or an open question lands inside 15 to 20 seconds.
3. The title is one clear question or one clear claim about one thing.
4. Exact numbers: 374,142 bunkers. 96,000,000 balls. $15 trillion. Odd, specific numbers read as true.
5. Each channel has one recipe and repeats it. A viewer knows what a fern video is before clicking.

## Title shapes, with proof

| Shape | Example | Score on its channel |
|---|---|---|
| Why + exact number + odd thing | "Why Are 96,000,000 Black Balls on This Reservoir?" | 10.2x |
| The REAL reason | "The REAL Reason McDonalds Ice Cream Machines Are Always Broken" | 3.8x |
| The [person] who [did the unthinkable] | "The Kids Who Hacked The CIA" | 4.8x |
| What if | "What If You Just Keep Digging?" | 6.2x |
| X is weirder than you think | "The Sun Is Weirder Than You Think" | 4.8x |
| What's hidden under / really happening at | "What's Hidden Under Antarctica?" | 4.8x |
| Subject, Mapped / Explained | "The Worst War You Never Learned About, Mapped" | 3.2x |
| How to actually [goal] (Evidence-Based) | "How To Actually Achieve Your Goals in 2026 (Evidence-Based)" | 10.2x |
| Claim / How [giant] became [state] | "$15 Trillion Money-Making Machine / How BlackRock Became Too Powerful" | 7.2x |

## Small channels doing this style

Pulled 2026-11-15: 8 searches for documentary and explainer styles, 207 videos, 69 winners and 69 losers inside each channel size. Digest: `data/deep/infotainment-small.digest.md`. The search also brought TV clips and full Netflix films, which were ignored.

What a small channel can do with this recipe:

- "How a Chinese Spy Got Inside Nvidia" 20,000 subs, 2.85M views, 142x, posted days before the pull. It opens exactly like fern: "In Singapore, the boss of the most valuable company on Earth is having dinner with a Chinese spy." Chapters are story beats: Dinner in Singapore, The Man With the Key, The Locked Door, The Memo, The Empty Chair. It is a tech and AI story told as a spy film. This is the user's niches meeting, proven on a 20,000 subscriber channel.
- "Nepal's 2026 Disaster Explained: The Glacier That Wiped Out a Valley" 36,500 subs, 5.24M views, 143x. A fresh event, explained fully, nine days after it happened. First chapter is a date: "The Morning of August 26, 2026".
- "The Rise and Fall of Andrew Tate's $1B Empire" 11,800 subs, 792,105 views, 67x. It worked, and the top comments show the format wearing out: "If I had a nickel for every rise and fall video of Andrew..." 858 likes.

The numbers:

- Winners run long: median 29 minutes against 17 for losers. Small channels win here with depth, not brevity.
- Pipes and hashtags in the title: winners 30%, losers 48%.
- Title length is the same on both sides, 53 characters.

So the recipe transfers. A date-and-scene opening, story-beat chapters and a real subject worked for channels of 11,000 to 36,000 subscribers. Timing helped two of the three: one rode a fresh event, one a company in the news. (DATA)

## The user's version

He cannot fly to Antarctica or film inside the Navy's test pool. What transfers to a desk and a motion designer:

- fern's opening. Date, place, one person, present tense. Works for any AI or tech story with a human in it. "It's November 2022. A small team in San Francisco presses a button."
- Veritasium's object opening. "This is a GPU." "This is one token." Show it, name it, then break a belief.
- Johnny Harris's evidence style. Maps, documents and screenshots on screen as proof. He has the design skill for it.
- Think School's India frame. AI and tech stories told for Indian viewers, in Hindi and English. Two of that channel's top nine are AI stories already.
- Pick one recipe and keep it for ten videos.

Three starting ideas (GUESS until tested):
1. "The Kids Who Broke ChatGPT" in fern's style.
2. "Why Does One AI Chip Cost More Than a House?" in Veritasium's style.
3. "The REAL Reason Your AI Bill Keeps Going Up" for Indian viewers.

## Weak or unknown

- These are giants. A score of 5x on Veritasium is 60 million views. The recipes are sound. The reach is theirs.
- Comments were read on 28 videos, the top 4 per channel. Some top comments are bot adverts for ebooks and were ignored.
- No losers to compare. This shows what their best videos do, not what their worst lack.
- Think School needs a second pull for captions.
- Small channels doing this style were covered earlier in `library/smallwins.md` and `library/formulas.md`.
