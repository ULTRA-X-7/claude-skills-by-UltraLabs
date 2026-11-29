#!/usr/bin/env python3
"""build_thumb_library: make one page of YouTube thumbnails, winners beside losers, with notes.

Usage: python build_thumb_library.py
Reads data/deep/*.deep.json and data/pull3/infotainment-channels.json.
Writes thumbnail-library.html in the skill folder. Open it in a browser.
Thumbnails load from YouTube, so it needs the internet.
Created by <your brand>. Free to use, not for sale.
"""
import html
import json
import os
import re

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R)

NOTES = {
    "ai-versus": ("AI versus AI", "Story niche. The thumbnail matters here.",
                  ["The result itself: the game or world each AI made, side by side.",
                   "Words that are a plot moment: ONE MUST BE SACRIFICED, WAIT, WE ARE ALL AI?, IT GOT WEIRD, THEY ALL AGREED.",
                   "Model logos as team badges over each result."],
                  ["Words that are advice or a label: BEST AI CODE EDITOR, FREE AI AGENT, SWITCH NOW, Coders use this.",
                   "A presenter's face in 7 of 15. Winners have a face in 3 of 15.",
                   "Logos with nothing happening."],
                  "Both sides use the split and the logos. What separates them is that winners show what happened and losers say what to do. The picture is a scene from a story, and the viewer wants the ending."),
    "ai-launches": ("New model launches", "Story niche. The thumbnail matters here.",
                    ["The model's output on screen: six cars labelled Low to Ultra, Minecraft in three engines.",
                     "A short claim about the model: OPUS 5.5 CAN DO THIS!, ITS OVER, Haiku 5.5 ARMY.",
                     "A ladder you can read at a glance."],
                    ["Presenter, model name and a badge: NEW, FREE, AGI FINALLY?, It does everything.",
                     "A face plus a logo in 9 of 15. Winners 5 of 15.",
                     "The model's name with no proof of what it did."],
                    "On launch week everyone has the model's logo. The winner is the one whose picture already shows the result. The viewer clicks to check the claim with their own eyes."),
    "ai-news": ("AI news and what it means", "Story niche. The thumbnail matters here.",
                ["One subject on a dark ground: a chip cut open, a simple chart, one worried face.",
                 "Two to six words that warn: INSIDE ONE CHIP, After The Burst, WE HAVE 24 MONTHS, THE NEXT FEW YEARS WILL BREAK PEOPLE.",
                 "Calm design. It reads as serious."],
                ["News screenshots with channel logos and lower-third bars.",
                 "Collages of several famous faces.",
                 "100% FREE and other tutorial badges in a news search."],
                "Winners look like a documentary poster. Losers look like a TV clip. A poster promises a story with an ending. A clip promises 90 seconds of talk the viewer has already heard."),
    "gaming-gta": ("GTA gameplay", "Story niche. The thumbnail matters here.",
                   ["A game character in close-up doing something: Trevor mid-rage.",
                    "A claim that fights the picture: YEAH. ITS GTA 5 over a shot that looks like GTA 6.",
                    "A rarity number in a circle: 0.001%. A count: 75 MODS."],
                   ["Real people's faces pasted beside game art, 4 of 15.",
                    "Bright mega-ramp scenes with children's cartoon characters.",
                    "Lists about an unreleased game."],
                   "The game is the star, not the creator. Winners pick one moment a GTA player will know at once and add a number or a claim that makes them doubt their eyes."),
    "gaming-aaa-trend": ("AAA and trend games", "Mixed. One overused look to avoid.",
                         ["One big number or word: 100%, HELL, 100% PAIN.",
                          "One creature or character, large.",
                          "The play-along stage shown plainly for interactive videos."],
                         ["The year-span collage: 1989 to 2026 with a wall of box art. It is in 7 of the 15 losers.",
                          "TOP 10 and TOP 25 list badges.",
                          "Three faces reacting."],
                         "The year-span collage worked once and is now the crowd look. It sits in the losers far more than the winners. A single stark number or image stands out against it."),
    "gaming-minecraft-roblox": ("Minecraft and Roblox", "Mixed. One overused look to avoid.",
                                ["The play-along itself: a grid of items with a level counter, a bright obby path seen from the player's eyes.",
                                 "A clear game name in big letters: OBBY RUN, CHEESE ESCAPE.",
                                 "A creator's known skin for fan compilations."],
                                ["100 DAYS thumbnails with a Day 1 and Day 100 split. Five of the 15 losers.",
                                 "Girls against boys, pros against noobs.",
                                 "Reaction faces over gameplay."],
                                "The 100 days look is saturated. Winners show the viewer the thing they will do or see in the first second, with no promise that needs faith."),
    "ai-courses": ("AI courses and tutorials", "Tutorial niche. The thumbnail does NOT separate winners from losers.",
                   ["Presenter, tool logo, FULL COURSE. The same as the losers.",
                    "A few use feeling words: BRUTAL REALITY, This is Easy... I promise.",
                    "One hand-drawn diagram (the Karpathy deep dive)."],
                   ["Presenter, tool logo, FULL COURSE, hours count.",
                    "Monetized, $1.4M, income badges.",
                    "Course-platform branding."],
                   "Look at both sides. They are the same thumbnail. In this niche the title did the work: a stated time, a named beginner, the viewer's language. Do not spend days on a course thumbnail. Spend them on the idea and the title."),
    "ai-automations": ("AI automations and agents", "Tutorial niche. The thumbnail does NOT separate winners from losers.",
                       ["Mostly presenter plus tool, same as losers.",
                        "A few show a diagram of the idea, or just the tool logo with 2 MINUTES OF.",
                        "BRUTAL REALITY again."],
                       ["Presenter plus tool plus FULL COURSE.",
                        "Monetized and money badges.",
                        "CONTENT ON AUTOPILOT."],
                       "Same finding as courses. The angle (teach against sell) and the title separate them. If the user wants an edge here, a clean drawn diagram is the one look almost nobody uses."),
    "ai-prompting": ("Prompting", "Tutorial niche. Small difference.",
                     ["Words that are a claim or a command: THIS SH*T WORKS, YOU'RE USING AI WRONG, Perfect Prompt.",
                      "A time: Claude 20 Min, MASTER Claude IN 1 HOUR.",
                      "A small count: 7 SIMPLE PROMPTS."],
                     ["MUST KNOW PROMPT TIPS, COPY THESE, write 10x better PROMPTS.",
                      "Topic labels: Prompt Engineering vs RAG vs Fine-Tuning.",
                      "Course branding."],
                     "Both sides are a face and bold words. Winners' words say something about the viewer (you are doing it wrong, this works). Losers' words name the topic. Small sample, so hold this lightly."),
    "ai-video-image": ("AI video and image", "Tutorial niche. The thumbnail does NOT separate winners from losers.",
                       ["Presenter, model name, FREE and Unlimited. Same as losers.",
                        "The made image or frame shown large in a few.",
                        "A versus split for the comparison video."],
                       ["Presenter, model name, FREE and Unlimited, No Login.",
                        "Tutorial, Master Class, Step by Step.",
                        "Trend-name thumbnails."],
                       "No visible difference. The free promise, the language and the exact trend in the title did the work. The user's edge is showing a finished, graded result that looks better than everyone's raw output."),
}

ORDER = ["ai-versus", "ai-launches", "ai-news", "gaming-gta", "gaming-aaa-trend", "gaming-minecraft-roblox",
         "ai-prompting", "ai-courses", "ai-automations", "ai-video-image"]


def e(t):
    t = re.sub("[\U0001F300-\U0001FAFF☀-➿]", "", t or "")
    for a, b in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'), ("–", "-"), ("—", "-")):
        t = t.replace(a, b)
    return html.escape(t.strip())


def card(r, score):
    return ('<a class="c" href="https://www.youtube.com/watch?v={id}" target="_blank" rel="noopener">'
            '<img loading="lazy" src="https://i.ytimg.com/vi/{id}/mqdefault.jpg" alt="">'
            '<b>{score}</b><span>{title}</span><i>{views} views, {subs} subs</i></a>').format(
        id=r["id"], score=score, title=e(r["title"])[:90], views="{:,}".format(r["views"]),
        subs="{:,}".format(r.get("subs", 0)) if r.get("subs") else "?")


parts, nav = [], []
for key in ORDER:
    p = "data/deep/" + key + ".deep.json"
    if not os.path.exists(p):
        continue
    d = json.load(open(p, encoding="utf-8"))
    name, kind, wins, loses, why = NOTES[key]
    W = sorted(d["winners"], key=lambda r: (r.get("tier") != "small", -r["ratio"]))[:15]
    L = sorted(d["losers"], key=lambda r: (r.get("tier") != "small", r["ratio"]))[:15]
    nav.append('<a href="#{}">{}</a>'.format(key, e(name)))
    parts.append("""
<section id="{key}">
<h2>{name}</h2>
<p class="kind">{kind}</p>
<div class="why"><h3>Why it worked</h3><p>{why}</p></div>
<div class="two">
<div><h3 class="w">Winners show</h3><ul>{wins}</ul><div class="g">{wc}</div></div>
<div><h3 class="l">Losers show</h3><ul>{loses}</ul><div class="g">{lc}</div></div>
</div>
<p class="foot">Playbook: playbooks/{pb}.md. Winners and losers are the top and bottom third by views per subscriber, inside each channel size. Small channels shown first.</p>
</section>""".format(key=key, name=e(name), kind=e(kind), why=e(why),
                     wins="".join("<li>" + e(x) + "</li>" for x in wins),
                     loses="".join("<li>" + e(x) + "</li>" for x in loses),
                     wc="".join(card(r, "{}x subs".format(r["ratio"])) for r in W),
                     lc="".join(card(r, "{}x subs".format(r["ratio"])) for r in L),
                     pb="gaming" if key.startswith("gaming") else key))

p = "data/pull3/infotainment-channels.json"
if os.path.exists(p):
    rows = json.load(open(p, encoding="utf-8"))
    ch = {}
    for r in rows:
        ch.setdefault(r["channel"], []).append(r)
    nav.append('<a href="#infotainment">Infotainment channels</a>')
    blocks = "".join('<h3>{}</h3><div class="g six">{}</div>'.format(
        e(c), "".join(card(r, "{}x channel normal".format(r["x_median"])) for r in rs[:6])) for c, rs in ch.items())
    parts.append("""
<section id="infotainment">
<h2>Infotainment: the seven channels</h2>
<p class="kind">Each channel's best videos against its own normal. No losers pulled for these, so this shows their winning look, not a comparison.</p>
<div class="why"><h3>What to look for</h3><p>Each channel keeps one look. See how few words they use, how one object or one face carries the frame, and how the words add to the title and never repeat it. Judge them at this small size, the size a viewer sees.</p></div>
{}
<p class="foot">Playbook: playbooks/infotainment.md.</p>
</section>""".format(blocks))

page = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Thumbnail Library</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;900&display=swap" rel="stylesheet">
<style>
:root{{--ink:#141311;--bone:#EFE9DC;--mute:#9a9486;--line:#2c2a26;--orange:#FF5A1F}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--ink);color:var(--bone);font:15px/1.5 Archivo,Arial,sans-serif}}
header{{padding:40px 24px 20px;max-width:1400px;margin:0 auto}}
h1{{font-weight:900;font-size:clamp(34px,6vw,72px);line-height:.95;margin:0 0 14px;letter-spacing:-.02em;text-transform:uppercase}}
h1 em{{font-style:normal;color:var(--orange)}}
header p{{max-width:70ch;color:var(--mute);margin:0 0 8px}}
nav{{position:sticky;top:0;background:var(--ink);border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:10px 24px;display:flex;gap:14px;overflow-x:auto;white-space:nowrap;z-index:5}}
nav a{{color:var(--bone);text-decoration:none;font-weight:600;font-size:13px}}
nav a:hover{{color:var(--orange)}}
section{{max-width:1400px;margin:0 auto;padding:44px 24px;border-bottom:1px solid var(--line)}}
h2{{font-weight:900;font-size:clamp(26px,3.4vw,44px);margin:0;text-transform:uppercase;letter-spacing:-.01em}}
.kind{{color:var(--orange);font-weight:600;margin:4px 0 18px}}
.why{{border:1px solid var(--line);padding:16px 18px;margin:0 0 22px;max-width:90ch}}
.why h3{{margin:0 0 6px}}
.why p{{margin:0}}
h3{{font-weight:900;font-size:14px;text-transform:uppercase;letter-spacing:.06em;margin:18px 0 8px}}
h3.w{{color:var(--bone)}} h3.l{{color:var(--mute)}}
ul{{margin:0 0 14px;padding-left:18px;color:var(--bone)}}
li{{margin:0 0 4px}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:28px}}
.g{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}}
.g.six{{grid-template-columns:repeat(6,1fr)}}
.c{{display:block;color:inherit;text-decoration:none}}
.c img{{width:100%;aspect-ratio:16/9;object-fit:cover;display:block;background:#222}}
.c b{{display:block;font-weight:900;font-size:13px;color:var(--orange);margin-top:5px}}
.c span{{display:block;font-size:12px;line-height:1.3}}
.c i{{display:block;font-style:normal;font-size:11px;color:var(--mute)}}
.c:hover img{{outline:2px solid var(--orange)}}
.foot{{color:var(--mute);font-size:12px;margin:18px 0 0}}
footer{{max-width:1400px;margin:0 auto;padding:28px 24px;color:var(--mute);font-size:12px}}
@media (max-width:900px){{.two{{grid-template-columns:1fr}}.g.six{{grid-template-columns:repeat(3,1fr)}}}}
@media (max-width:520px){{.g,.g.six{{grid-template-columns:repeat(2,1fr)}}}}
</style></head><body>
<header>
<h1>Thumbnail <em>Library</em></h1>
<p>Real YouTube thumbnails from the user's niches. On the left, videos that got far more views than their channel size predicts. On the right, videos from channels of the same size that got far fewer. Look at them at this small size, the size a viewer sees.</p>
<p>The big lesson: in story niches the thumbnail separates winners from losers. In tutorial niches both sides look the same, and the title and idea did the work.</p>
<p>Click any thumbnail to open the video. Learn the idea behind it. Never copy the picture.</p>
</header>
<nav>{nav}</nav>
{body}
<footer>Pulled 2026-11-15 with tools/deepread.py. View counts are lifetime, subscriber counts are today's, both rounded by YouTube. Created by <your brand>.</footer>
</body></html>""".format(nav="".join(nav), body="".join(parts))
open("thumbnail-library.html", "w", encoding="utf-8", newline="\n").write(page)
print("wrote thumbnail-library.html,", len(parts), "sections,", len(page) // 1024, "KB")
