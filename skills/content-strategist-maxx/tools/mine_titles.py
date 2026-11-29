"""Mine title patterns: winners vs losers, inside each channel-size tier."""
import glob
import html
import json
import re
import statistics

rows, seen = [], set()
for f in sorted(glob.glob("all[ABC].json")):
    for r in json.load(open(f, encoding="utf-8")):
        if r["id"] not in seen and r.get("subs", 0) > 0:
            seen.add(r["id"])
            rows.append(r)

GAME = ("gaming", "game", "minecraft", "roblox")
INFO = {l.strip() for l in open("q4.txt", encoding="utf-8") if l.strip()}


def niche(q):
    if q in INFO:
        return "Infotainment"
    if any(g in q for g in GAME):
        return "Gaming"
    return "AI and tech"


def tier(s):
    return "Small (<100k)" if s < 100_000 else "Medium (100k-1M)" if s < 1_000_000 else "Big (1M+)"


FEATS = [
    ("Has a number", lambda t: bool(re.search(r"\d", t))),
    ("Says a length of time (in 10 minutes)", lambda t: bool(re.search(r"\b\d+\s?(min|mins|minutes|hours?|hrs?|seconds?|days?)\b", t, re.I))),
    ("Starts with How", lambda t: t.lower().startswith("how")),
    ("Starts with Why", lambda t: t.lower().startswith("why")),
    ("Starts with I / My / We", lambda t: bool(re.match(r"(i|my|we)\b", t, re.I))),
    ("Has 'Every' or 'Entire' or 'All'", lambda t: bool(re.search(r"\b(every|entire|all|complete|full)\b", t, re.I))),
    ("Has 'Explained'", lambda t: "explained" in t.lower()),
    ("Has 'vs'", lambda t: bool(re.search(r"\bvs\.?\b", t, re.I))),
    ("Has 'beginner' or 'tutorial' or 'course' or 'guide'", lambda t: bool(re.search(r"beginner|tutorial|course|guide|masterclass", t, re.I))),
    ("Is a question (?)", lambda t: "?" in t),
    ("Has brackets ( ) or [ ]", lambda t: bool(re.search(r"[(\[]", t))),
    ("Has a word in ALL CAPS", lambda t: bool(re.search(r"\b[A-Z]{4,}\b", t))),
    ("Has a negative word (failed, worst, dead, trap, wrong, problem, never, stop)", lambda t: bool(re.search(r"fail|worst|dead|died|trap|wrong|problem|never|stop|destroy|kill|broke|disturbing|dark|scar", t, re.I))),
    ("Names a tool or brand (ChatGPT, Claude, Gemini, n8n, Windows...)", lambda t: bool(re.search(r"chatgpt|claude|gemini|gpt|openai|n8n|cursor|windows|nvidia|notebooklm|copilot|roblox|minecraft", t, re.I))),
    ("Has a pipe or hashtag (SEO stuffing)", lambda t: "|" in t or "#" in t),
    ("Has money ($)", lambda t: "$" in t),
    ("Short title (under 40 characters)", lambda t: len(t) < 40),
    ("Long title (over 70 characters)", lambda t: len(t) > 70),
]

for r in rows:
    r["tier"] = tier(r["subs"])
    r["niche"] = niche(r["query"])

out = ["Rows: {} videos, {} channels.".format(len(rows), len({r["channel_id"] for r in rows})), ""]
groups = {}
for r in rows:
    groups.setdefault(r["tier"], []).append(r)
split = {}
for name in ("Small (<100k)", "Medium (100k-1M)", "Big (1M+)"):
    g = sorted(groups.get(name, []), key=lambda r: r["ratio"])
    k = len(g) // 3
    lose, win = g[:k], g[-k:]
    split[name] = (win, lose)
    out.append("## {}: {} videos. Winners = top third by views per subscriber ({}), losers = bottom third ({}).".format(name, len(g), len(win), len(lose)))
    out.append("Winner cut: {}x subs or more. Loser cut: {}x or less. Median winner length {} min, loser {} min.".format(
        win[0]["ratio"] if win else 0, lose[-1]["ratio"] if lose else 0,
        int(statistics.median(r["duration"] for r in win) / 60) if win else 0,
        int(statistics.median(r["duration"] for r in lose) / 60) if lose else 0))
    out.append("| Title trait | Winners | Losers | Gap |")
    out.append("|---|---|---|---|")
    table = []
    for label, fn in FEATS:
        w = 100 * sum(fn(r["title"]) for r in win) / max(len(win), 1)
        l = 100 * sum(fn(r["title"]) for r in lose) / max(len(lose), 1)
        table.append((w - l, label, w, l))
    for gap, label, w, l in sorted(table, reverse=True):
        out.append("| {} | {:.0f}% | {:.0f}% | {:+.0f} |".format(label, w, l, gap))
    wl = statistics.median(len(r["title"]) for r in win) if win else 0
    ll = statistics.median(len(r["title"]) for r in lose) if lose else 0
    out.append("Median title length: winners {} characters, losers {}.".format(int(wl), int(ll)))
    out.append("")

out.append("## Winners by niche and tier (count)")
for name, (win, lose) in split.items():
    c = {}
    for r in win:
        c[r["niche"]] = c.get(r["niche"], 0) + 1
    out.append("- {}: {}".format(name, c))
out.append("")
out.append("## Top 12 winners per tier")
for name, (win, lose) in split.items():
    out.append("### " + name)
    for r in sorted(win, key=lambda r: -r["ratio"])[:12]:
        out.append("- {}x | {:,} views | {:,} subs | {} | {}".format(r["ratio"], r["views"], r["subs"], r["channel"], r["title"]))
open("mine.md", "w", encoding="utf-8").write("\n".join(out))

# contact sheets: winners left, losers right
for i, (name, (win, lose)) in enumerate(split.items()):
    w = sorted(win, key=lambda r: -r["ratio"])[:15]
    l = sorted(lose, key=lambda r: r["ratio"])[:15]

    def cells(sel):
        return "".join('<div><img src="https://i.ytimg.com/vi/{}/mqdefault.jpg"><p>{}x {}</p></div>'.format(
            r["id"], r["ratio"], html.escape(r["title"][:48])) for r in sel)
    open("tier{}.html".format(i), "w", encoding="utf-8").write(
        '<!doctype html><meta charset=utf-8><title>{0}</title><style>body{{margin:6px;font:10px/1.15 Arial;background:#fff}}'
        '.w{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}.g{{display:grid;grid-template-columns:repeat(3,1fr);gap:5px}}'
        'img{{width:100%;display:block}}p{{margin:1px 0 0;height:12px;overflow:hidden}}h2{{font-size:13px;margin:0 0 4px}}</style>'
        '<div class=w><div><h2>{0} WINNERS</h2><div class=g>{1}</div></div><div><h2>{0} LOSERS</h2><div class=g>{2}</div></div></div>'.format(
            html.escape(name), cells(w), cells(l)))
print("\n".join(out[:3]))

# ---- per niche, with winner/loser labels taken inside each tier ----
lab = {}
for name, (win, lose) in split.items():
    for r in win:
        lab[r["id"]] = "W"
    for r in lose:
        lab[r["id"]] = "L"
o2 = []
for nn in ("AI and tech", "Gaming", "Infotainment"):
    W = [r for r in rows if r["niche"] == nn and lab.get(r["id"]) == "W"]
    L = [r for r in rows if r["niche"] == nn and lab.get(r["id"]) == "L"]
    o2.append("## {}: {} winners, {} losers (labels set inside each size tier)".format(nn, len(W), len(L)))
    o2.append("Median length: winners {} min, losers {} min. Median title: winners {} chars, losers {}.".format(
        int(statistics.median(r["duration"] for r in W) / 60), int(statistics.median(r["duration"] for r in L) / 60),
        int(statistics.median(len(r["title"]) for r in W)), int(statistics.median(len(r["title"]) for r in L))))
    t = []
    for label, fn in FEATS:
        w = 100 * sum(fn(r["title"]) for r in W) / max(len(W), 1)
        l = 100 * sum(fn(r["title"]) for r in L) / max(len(L), 1)
        t.append((w - l, label, w, l))
    for gap, label, w, l in sorted(t, reverse=True):
        if abs(gap) >= 5:
            o2.append("| {} | {:.0f}% | {:.0f}% | {:+.0f} |".format(label, w, l, gap))
    o2.append("")
    for tn in ("Small (<100k)", "Medium (100k-1M)", "Big (1M+)"):
        top = sorted([r for r in W if r["tier"] == tn], key=lambda r: -r["ratio"])[:7]
        o2.append("Top {} winners:".format(tn))
        for r in top:
            o2.append("- {}x | {:,} | {:,} subs | {}m | {} | {}".format(r["ratio"], r["views"], r["subs"], r["duration"] // 60, r["channel"], r["title"][:95]))
    bot = sorted(L, key=lambda r: r["ratio"])[:6]
    o2.append("Sample losers:")
    for r in bot:
        o2.append("- {}x | {:,} | {:,} subs | {} | {}".format(r["ratio"], r["views"], r["subs"], r["channel"], r["title"][:95]))
    o2.append("")
open("mine2.md", "w", encoding="utf-8").write("\n".join(o2))
json.dump(rows, open("all_rows.json", "w", encoding="utf-8"), ensure_ascii=False)
