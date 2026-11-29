# Real hooks: what top Shorts say in the first 3 seconds

Pulled on 2026-11-15 with `tools/shorthooks.py`. For each channel, the Shorts that most beat the channel's own normal, and the words spoken up to second 3. Read from YouTube's captions, so small errors in wording are the captions' own.

63 hooks from 10 tech, AI and science channels. Another 57 top Shorts gave no captions: some have no speech, some were blocked after many requests. Animated channels such as Zack D. Films and Kurzgesagt are missing for that reason and need a second pull.

## The numbers

- Words spoken in the first 3 seconds: median 11, most between 8 and 14. That is about 3.7 words a second. No pause, no breath, no greeting.
- Not one of the 63 opens with a greeting, a name or "in this video".
- Nearly all name the subject inside the first 3 seconds.

## The shapes, counted

| Shape | How many of 63 | Median score |
|---|---|---|
| Other | 14 | 7.5x |
| Show and name | 11 | 8.3x |
| News: X just did Y | 7 | 6.4x |
| Range or versus, said straight | 6 | 11.4x |
| Story start | 5 | 5.2x |
| Did you know | 4 | 22.4x |
| Big verdict | 4 | 6.3x |
| Test setup | 3 | 7.8x |
| Belief, then the break | 2 | 4.8x |
| Fast list | 2 | 3.2x |
| Question to the viewer | 2 | 6.8x |
| Command or warning | 2 | 31.4x |
| Reaction first | 1 | 23.3x |

Score is views against the channel's own median. With 63 hooks the counts show what is common. They do not prove which shape is best.

## The shapes, with the real lines

1. Show and name. Hold the thing up and say what it is. The most used shape.
   - "This is an AI supercomputer with 2 terabytes of RAM." NetworkChuck, 17.2x
   - "This old laptop is one of the most insane builds that I have ever seen." Linus Tech Tips, 35.8x
   - "This guy is literally teaching a fly to drive a car." Matthew Berman, 4.6x

2. The title, said out loud, then go. No setup at all.
   - "$10 remote control boat versus $10 remote control car. Let's go." Mrwhosetheboss, 36.2x, 284M views
   - "$1 lightsaber all the way to a $2,500 lightsaber." Mrwhosetheboss, 9.7x
   - "Five most painful alarm clocks in the world. Number five is..." Mrwhosetheboss, 13.8x

3. Did you know, plus a thing they can try.
   - "Did you know you can't name a folder Con in Windows? No seriously, go try it." NetworkChuck, 119.4x
   - "Did you know that the color of a USB port is commonly an indicator of both its speed and features?" Linus Tech Tips, 14.2x
   - "I bet you didn't know this Gmail hack." NetworkChuck, 30.6x

4. News: somebody just did something.
   - "Anthropic just sent a letter to the US government saying..." Matthew Berman, 7.8x
   - "Raspberry Pi released this today." NetworkChuck, 70.1x
   - "The company famous for turning text to AI images just built this." Matt Wolfe, 21.1x

5. A belief, then the break.
   - "I always thought computers were better at math than people, until I tried to add 0.1 to 0.2." Fireship, 6.7x
   - "In kindergarten they taught us that the primary colors were red, blue and yellow. But that was a lie." Fireship, 2.8x

6. A command or a warning.
   - "You need to stop clicking on shortened links." NetworkChuck, 36.6x
   - "Here's how you get past any paywall for free." NetworkChuck, 26.1x

7. A big verdict, then the proof.
   - "Best model I have ever used. Here are four things that you should do with it right now." Matthew Berman, 6.1x
   - "Turns out you might never pay for software again." Matthew Berman, 6.5x

8. A story that starts mid-moment.
   - "Um, I accidentally turned Claude Desktop into a hacker. Watch this." NetworkChuck, 12.7x
   - "I was in a virtual meeting yesterday and this dude would not stop making eye contact with me." Fireship, 2.3x
   - "So, I took this phone out of my bag the other day, and it's just covered in scratches." MKBHD, 5.2x

9. A question the picture makes you want answered.
   - "What will happen to this weight if you cut the green rope?" Veritasium, 11.3x

10. The reaction first.
    - "OH, NO. WHAT DO I DO?" Linus Tech Tips, 23.3x

11. A test, stated plainly.
    - "I've purchased 10,000 shade balls to try to swim in." Veritasium, 13.9x

## For the user's tech and AI Reels

Easiest to make at a desk: shapes 3, 4, 6, 7 and 8. Shape 3 fits him best. One odd true thing about Claude, ChatGPT or Windows that the viewer can try in ten seconds is also the thing people send to a friend.

Keep the shape. Change the subject and every word. Say it at 3 to 4 words a second.

## Infotainment and gaming Shorts (second pull, 2026-11-15)

Seven channels, top 6 Shorts each against the channel's own normal. Captions came back for 12 of 36. Raw: `data/pull3/shorts-gaming-infotainment.md`.

Infotainment. Cleo Abram's six best Shorts all open on a question or an odd fact, then turn it at once.

| Score | Views | First words | Shape |
|---|---|---|---|
| 13.3x | 30M | "What would happen if Earth actually was flat? Would we fall off? Would we spin into the edge? It's even weirder than you think." | Question, two wrong guesses, then a promise |
| 8.9x | 20M | "In Antarctica, you're never allowed to pee on the ice, not even when you're hiking for hours. It's because..." | Odd rule, then the reason |
| 7.6x | 17M | "This is the first ever footage of a giant squid in its natural habitat. It took decades and a lot of creative engineering. Step one..." | Show and name, then steps |
| 7.1x | 16M | "Why are there more tornadoes in the United States than anywhere else on Earth? By a lot. And nearly all of them happen right here." | Question, with a place pointed at |
| 6.7x | 15M | "Why does the ball for the World Cup look like this and not this?" | This, not this, with two objects |
| 5.8x | 13M | "Earth has an evil twin, and it could have life." | A claim with a twist in ten words |

Johnny Harris: "Let me show you what today's nukes look like and how they work. This is a modern nuclear weapon." 8.5M. His top Short titles are news with a verdict: "The U.S. Just Got Bigger" 13M, "China just violated Japan's airspace (NOT GOOD)" 10M.

Her pattern in one line: ask the question out loud, say "it's weirder than you think" or point at the thing, and start the answer inside 8 seconds. It is the same question shape as her long titles, cut to one breath.

Gaming. Most top gaming Shorts open with no setup at all: a scream, a laugh, or the clip mid-action. CaseOh's best open on "I'm so sorry. I am so sorry." and "Come on, man." The hook is the reaction, and the title carries the context: "This Sausage Game Had CaseOh TWEAKING!", "CaseOh LOST IT When Teaching His Sister To Drive!". Roblox news Shorts lean on feeling words in the title: "BAD NEWS..", "HE BROKE ROBLOX", "kids can't play roblox anymore". Mythpat's biggest Hindi Shorts tie to a famous name or a moment: "First Indian To Buy GTA 6" 38M.

For gaming Reels this means: start on the funniest or loudest second, and let the on-screen text say what is going on. No spoken setup.

No captions at all came back for Zack D. Films, KreekCraft or Mythpat, so their spoken hooks are still unknown.

## Mark Rober's Shorts (re-pull after the caption fix, 2026-11-16)

All seven of his top Shorts came through. Three use the same shape, and they are among the most viewed Shorts anywhere.

| Views | First words |
|---|---|
| 638M | "This is a Slinky, and this is the world's first infinite Slinky staircase. And I made it because as a kid, I would always try and see how..." |
| 619M | "This is a pound of Jell-O, but this is 30,000 lbs of Jell-O. And I made it because ever since I was a kid, I've always wondered what it would..." |
| 332M | "This is an egg. And this is also an egg that was first soaked in vinegar." |
| 322M | "Here's how to win a jelly bean guessing contest every time." |

The shape: "This is [normal thing]. And this is [the extreme or strange version]. I made it because [a wish from childhood]." Two objects, shown side by side, then a reason anyone can feel. Three sentences, about 8 seconds.

For the user, at a desk: "This is a normal prompt. And this is the same prompt after one line is added." "This is one AI answer. And this is 100 of them voting."

Still no captions after the fix, so these channels really have none on their Shorts: Zack D. Films, Mythpat, KreekCraft, Tech Burner, Dhruv Rathee. Their spoken hooks can only be read by listening.

## Every hook pulled

| Channel | Score | Views | Title | First 3 seconds | Shape |
|---|---|---|---|---|---|
| Fireship | 6.7x | 8,700,000 | Why do computers suck at math? | I always thought computers were better at math and people until I tried to add | Belief, then the break |
| Fireship | 2.8x | 3,600,000 | Why do computers use RGB for colors, and not RBY? | in kindergarten they taught us that the primary colors were red blue | Belief, then the break |
| NetworkChuck | 35.1x | 4,700,000 | This OS doesn't care if you get hacked... | cubes is the most secure operating system in the world | Big verdict |
| matthew_berman | 6.5x | 130,000 | AI Is Recreating Photoshop and Other Adobe Apps | Turns out you might never pay for software again. People are stealing | Big verdict |
| matthew_berman | 6.1x | 122,000 | What GPT-6 Astra Can Do | Best model I have ever used. Here | Big verdict |
| matthew_berman | 5.7x | 113,000 | What People Are Building With Jev Is Incredible | Jev might be the most important AI to come out since ChatGPT. | Big verdict |
| NetworkChuck | 36.6x | 4,900,000 | How Safe are Short Links? | you need to stop clicking on shorten links you've seen them before links like | Command or warning |
| NetworkChuck | 26.1x | 3,500,000 | get past paywalls for FREE!! | here's how you get past any paywall for free now you don't have to be some | Command or warning |
| NetworkChuck | 119.4x | 16,000,000 | You can make INVISIBLE folders?!?! | did you know you can't name a folder Con in Windows no | Did you know |
| NetworkChuck | 30.6x | 4,100,000 | Do you know this Gmail hack?? | I bet you didn't know this Gmail hack and it has to do with Spam emails | Did you know |
| LinusTechTips | 14.2x | 17,000,000 | USB Colors have meanings? | Did you know that the color of a USB port is commonly an indicator | Did you know |
| mkbhd | 6.3x | 33,000,000 | This Airless Basketball is 3D Printed! | so you might have heard about this this is Wilson's new airless | Did you know |
| Fireship | 4.0x | 5,200,000 | the untold history of web development | 1990 HTML is invented 94 CSS | Fast list |
| Fireship | 2.5x | 3,300,000 | 7 killer website features | every modern website needs seven features one legally | Fast list |
| NetworkChuck | 70.1x | 9,400,000 | NEW Raspberry Pi AI Hat Is a Massive Upgrade | Raspberry Pi released this today. The Raspberry Pi | News: X just did Y |
| mreflow | 21.1x | 338,000 | Midjourney Built What?!? | The company famous for turning text to the AI images just built | News: X just did Y |
| matthew_berman | 7.8x | 155,000 | Claude got attacked | Anthropic just sent a letter to the US government saying | News: X just did Y |
| matthew_berman | 6.4x | 128,000 | GPT 5.6 is officially BANNED | The Trump administration just asked OpenAI to stagger | News: X just did Y |
| mreflow | 5.6x | 89,000 | Codex Can Now "Copy" Your Tasks | Open AI rolled out record and replay. You can call | News: X just did Y |
| aiadvantage | 4.0x | 26,000 | New Google Platform to Learn Any AI Skill! | If you want to learn about AI from Google for free, they just | News: X just did Y |
| Fireship | 2.3x | 3,000,000 | Uh oh... AI-search engine for developers has emerged | just as I predicted a few weeks ago a brand new search engine for developers | News: X just did Y |
| mreflow | 62.5x | 1,000,000 | Shopping Online Is About To Change Forever | There's this new word you're going to hear a lot this year. It's called | Other |
| aiadvantage | 44.7x | 288,000 | New Grok Companions are Wild | So, this was a release that gathered a lot of attention on the internet. It's | Other |
| aiadvantage | 16.7x | 108,000 | Gemini 3 is Ridiculously Good at Web Design! | Web designers are going crazier with the new Google release. The biggest | Other |
| aiadvantage | 13.0x | 84,000 | ChatGPT Agent is a HUGE Upgrade! | We have a banger for you today. We're going to launch chatt agent. | Other |
| veritasium | 11.5x | 53,000,000 | Falling ladders - why does this happen? | These two chain ladders were dropped at exactly the same time, | Other |
| veritasium | 9.3x | 43,000,000 | I call this the 'No, You Don't' Law | I like to think of lens's law as the no you don't law | Other |
| veritasium | 7.8x | 36,000,000 | How a slinky falls in slow motion #shorts | If you drop a slinkydangling under its own weight, | Other |
| mreflow | 7.3x | 117,000 | Viral Post Embarrassingly Exposes AI Haters | So, this account, put this image up on X and said, | Other |
| veritasium | 7.2x | 33,000,000 | The real science of black holes | you can never see anything enter a black | Other |
| matthew_berman | 6.8x | 136,000 | New BEST AI Memory System | Milla Jovovich has apparently got into agentic | Other |
| veritasium | 6.7x | 31,000,000 | Why we put spiders on soccer balls | The theory is simple. You show the spider a screen | Other |
| LinusTechTips | 6.3x | 7,600,000 | Linus Torvalds Accidentally Slams Elon Musk | It was a recent thing. Developers were asked to | Other |
| TEDEd | 1.5x | 199,000 | Why isn't Hisako Koyama more famous? #shorts | foreign | Other |
| TEDEd | 1.4x | 179,000 | Changing the future, one student voice at a time #shorts | I learned about Ted through my son and I researched | Other |
| veritasium | 11.3x | 52,000,000 | What happens if you cut the green rope? | What will happen to this weight if you cut the green rope? | Question to the viewer |
| Fireship | 2.3x | 3,000,000 | how god programmed birds probably | just look at this block of birds it's so Majestic but how do they | Question to the viewer |
| Mrwhosetheboss | 36.2x | 284,000,000 | $1000 RC Cars vs Boats | $10 remote control boat versus $10 remote control car. | Range or versus, said straight |
| Mrwhosetheboss | 13.8x | 108,000,000 | 5 Most Painful Alarm Clocks | Five most painful alarm clocks in the world. | Range or versus, said straight |
| Mrwhosetheboss | 13.1x | 103,000,000 | LOUDEST Whistle In The World | normal whistle all the way to the loudest whistle in the world this thing | Range or versus, said straight |
| Mrwhosetheboss | 9.7x | 76,000,000 | $1 vs $2,500 Lightsaber | $1 lightsaber all the way to a $2,500 lightsaber | Range or versus, said straight |
| Mrwhosetheboss | 9.7x | 76,000,000 | $10 vs $1,000 Air Purifier | $10 air purifier all the way to $1,000 air purifier. | Range or versus, said straight |
| mkbhd | 4.4x | 23,000,000 | Google Hits Back at iMessage! | so Google just flipped the tables on the iPhone a little | Range or versus, said straight |
| LinusTechTips | 23.3x | 28,000,000 | I Spilled Liquid on my PC...now what? | OH, NO. | Reaction first |
| LinusTechTips | 35.8x | 43,000,000 | this old laptop is still insane | This old laptop is one of the most insane | Show and name |
| NetworkChuck | 17.2x | 2,300,000 | 2TB of RAM in one AI Supercomputer... | This is an AI supercomputer with 2 terb | Show and name |
| Mrwhosetheboss | 10.1x | 79,000,000 | The BRIGHTEST Phone Flash In The World | this is an iPhone and this is the largest iPhone in the world | Show and name |
| mreflow | 10.0x | 160,000 | Personal Body Guard Robot - What could go wrong? | All right, this is the craziest thing I've seen today. This is | Show and name |
| mkbhd | 9.2x | 48,000,000 | This TECH Knife is Insane! | That is It's So, this | Show and name |
| mkbhd | 8.3x | 43,000,000 | The World's Largest iPhone Has a Secret... | all right so this is an iPhone 14 plus pretty big phone but how big do you think | Show and name |
| Mrwhosetheboss | 8.0x | 63,000,000 | The REAL Military Phone Case | This is the $150 Juggernaut phone case | Show and name |
| Mrwhosetheboss | 7.1x | 56,000,000 | Fastest RC Boat EVER!? | $10 all the way to a $1,000 remote control boat. So, | Show and name |
| mkbhd | 5.6x | 29,000,000 | This Product Shouldn't Exist | okay so I actually got this recently this is uh it came too late for | Show and name |
| matthew_berman | 4.7x | 94,000 | OpenAI Employee Arrested Over Recording Device | All right, this is straight out of a movie. An OpenAI employee was just | Show and name |
| matthew_berman | 4.6x | 92,000 | A Simulated Fruit Fly Is Learning to Drive | This guy is literally teaching a fly to drive a car. | Show and name |
| NetworkChuck | 12.7x | 1,700,000 | I Accidentally Turned Claude Into a Hacker... | Um, I accidentally turned Claw Desktop into a hacker. Watch | Story start |
| mkbhd | 6.7x | 35,000,000 | USB-C ALL the things! | Okay, I didn't know this was real. So, I opened this flashlight | Story start |
| mkbhd | 5.2x | 27,000,000 | This is not normal | So, I took this phone out of my bag the other day, and it's just covered | Story start |
| Fireship | 2.3x | 3,000,000 | real eyes realize AI lies | I was in a virtual meeting yesterday and this dude would not stop making | Story start |
| Fireship | 2.2x | 2,800,000 | my code works... why? | so i'm coding along just fine then out of nowhere this error comes up | Story start |
| veritasium | 13.9x | 64,000,000 | Can you swim in shade balls? | I've purchased 10,000 shade balls to try to swim in. Now, | Test setup |
| LinusTechTips | 7.8x | 9,400,000 | first person to say hi gets free PC | First person who walks up and says hi, they get a computer. Take a little | Test setup |
| mkbhd | 5.2x | 27,000,000 | Taking 1000 Steps In Every Smartwatch! | I'm curious how accurate the step counters are | Test setup |
