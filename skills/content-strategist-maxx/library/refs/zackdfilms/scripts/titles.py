"""Title traits vs views across every Zack D. Films Short in shorts_list.json.
For each trait: how many titles have it, their median views, lift vs channel median,
and its share in the top 10% vs the bottom 25%.
Usage: python -I titles.py
"""
import json, re, statistics as st, unicodedata

d = json.load(open("shorts_list.json", encoding="utf8"))
E = [x for x in d["entries"] if x.get("view_count") and x.get("title")]
V = sorted(x["view_count"] for x in E)
MED = st.median(V)
top_cut, low_cut = V[int(len(V) * 0.9)], V[int(len(V) * 0.25)]

def is_emoji(c):
    return unicodedata.category(c) == "So" or ord(c) > 0x1F000

BODY = r"\b(skin|blood|vein|veins|bone|bones|tooth|teeth|eye|eyes|ear|ears|nail|toenail|hair|stitch|stitches|splinter|cyst|wound|brain|heart|lung|stomach|uvula|tongue|nose|finger|fingers|body|knee|spine|sweat|pimple|tag|scar|surgery|tonsil|throat|belly|organ|organs)\b"
WAR = r"\b(war|soldier|soldiers|army|bullet|bullets|gun|guns|weapon|weapons|armor|trap|traps|mine|mines|sword|bomb|military|shooter|tank)\b"
FOOD = r"\b(food|mcdonald|mcflurry|pizza|candy|chocolate|eat|eating|cheese|egg|eggs|burger|soda|coke|meat|fruit|tootsie|gum|cereal)\b"
ANIMAL = r"\b(bee|bees|spider|spiders|tarantula|snake|snakes|shark|sharks|octopus|ant|ants|dog|dogs|cat|cats|fish|bird|birds|goat|frog|frogs|animal|animals|bug|bugs|insect|worm|worms|whale)\b"
MAGIC = r"\b(magic|trick|tricks|magician|card|cards)\b"
HISTORY = r"\b(ancient|history|historic|king|queen|president|washington|medieval|old|century|grave|graves|pharaoh|roman|romans|viking|vikings)\b"

traits = {
    "starts How": lambda t: t.lower().startswith("how "),
    "starts Why": lambda t: t.lower().startswith("why "),
    "starts What": lambda t: t.lower().startswith("what"),
    "starts The/This": lambda t: t.lower().startswith(("the ", "this ")),
    "real question mark ?": lambda t: "?" in t,
    "has emoji": lambda t: any(is_emoji(c) for c in t),
    "has (brackets)": lambda t: "(" in t,
    "EXPLAINED": lambda t: "explained" in t.lower(),
    "ALL CAPS word": lambda t: bool(re.search(r"\b[A-Z]{3,}\b", t)),
    "a number": lambda t: bool(re.search(r"\d", t)),
    "'you/your'": lambda t: bool(re.search(r"\byou(r)?\b", t.lower())),
    "<=5 words": lambda t: len(re.sub(r"[^\w\s']", "", t).split()) <= 5,
    "body / medical": lambda t: bool(re.search(BODY, t.lower())),
    "war / weapons": lambda t: bool(re.search(WAR, t.lower())),
    "food / brand": lambda t: bool(re.search(FOOD, t.lower())),
    "animals": lambda t: bool(re.search(ANIMAL, t.lower())),
    "magic / tricks": lambda t: bool(re.search(MAGIC, t.lower())),
    "history": lambda t: bool(re.search(HISTORY, t.lower())),
}

print(f"Shorts {len(E)}  channel median {MED:,.0f}  top10% from {top_cut:,}  bottom25% under {low_cut:,}\n")
print(f"{'trait':22} {'n':>5} {'median':>12} {'lift':>5} {'in top10%':>9} {'in bot25%':>9}")
rows = []
for name, f in traits.items():
    have = [x for x in E if f(x["title"])]
    if len(have) < 15:
        continue
    mv = st.median(x["view_count"] for x in have)
    topn = [x for x in E if x["view_count"] >= top_cut]
    low = [x for x in E if x["view_count"] < low_cut]
    pt = sum(f(x["title"]) for x in topn) / len(topn)
    pl = sum(f(x["title"]) for x in low) / len(low)
    rows.append((name, len(have), mv, mv / MED, pt, pl))
for r in sorted(rows, key=lambda r: -r[3]):
    print(f"{r[0]:22} {r[1]:5} {r[2]:12,.0f} {r[3]:5.2f} {r[4]:9.0%} {r[5]:9.0%}")
wc = [len(re.sub(r"[^\w\s']", "", x["title"]).split()) for x in E]
print("\nwords per title: median", st.median(wc))
