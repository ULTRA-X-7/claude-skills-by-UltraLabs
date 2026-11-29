#!/usr/bin/env python3
"""slopcheck: find and remove AI tells in a text file.

Usage:
  python slopcheck.py <file> [more files]     check, print FAIL / WARN lines
  python slopcheck.py --fix <file>            also repair what a machine can safely repair
                                              (dashes, curly quotes, ellipsis, praise openers);
                                              the old file is kept as <file>.bak
  python slopcheck.py --grade 6 <file>        max reading grade before FAIL (default 8)
  type draft.txt | python slopcheck.py        read from a pipe

FAIL = must fix. WARN = look and decide. Exit code 0 = PASS, 1 = FAIL.
Created by <your brand>. Free to use, not for sale.
"""
import re
import statistics
import sys

HARD_CHARS = {
    "—": "em dash",
    "–": "en dash",
    "“": "curly quote",
    "”": "curly quote",
    "‘": "curly quote",
    "’": "curly apostrophe",
    "…": "ellipsis character",
}

# Tell 1: stock words. Always wrong in the user's copy.
BANNED = [
    "delve", "delves", "delving", "tapestry", "testament", "pivotal", "crucial",
    "vibrant", "robust", "intricate", "intricacies", "realm", "foster", "fostering",
    "garner", "showcase", "showcasing", "underscore", "underscores", "leverage",
    "leveraging", "elevate", "unlock", "unleash", "seamless", "seamlessly",
    "game-changer", "game changer", "meticulous", "meticulously", "multifaceted",
    "interplay", "boasts", "enduring", "valuable insights", "deep dive",
    "additionally", "moreover", "furthermore", "serves as", "stands as",
    "plays a vital role", "plays a crucial role", "plays a key role",
    "underscores its importance", "a testament to", "rich history",
    "experts say", "experts agree", "many experts", "studies show",
    "research shows", "thrilled to announce", "i'm humbled",
    # Tell 2: opening filler
    "in today's world", "in today's fast-paced", "in the ever-evolving",
    "ever-evolving", "fast-paced world", "in the world of", "in the age of",
    "now more than ever",
    # Tell 3: closing filler
    "in conclusion", "in summary", "to sum up", "at the end of the day",
    "all in all", "the bottom line is",
    # Tell 4: praise and chat leftovers
    "great question", "good question", "fascinating topic", "i hope this helps",
    "let me know if", "certainly!", "absolutely!", "happy to help",
    # Tell 5: hedging
    "it's important to note", "it is important to note", "it's worth noting",
    "it is worth noting", "it's worth mentioning", "it is worth mentioning",
    "generally speaking", "may potentially", "might potentially",
    "it could be argued",
    # Tell 10: fake drama
    "here's the thing", "here's the kicker", "let that sink in", "the truth?",
    "the result?", "the best part?", "the catch?", "and honestly?",
    "spoiler alert", "plot twist:",
    # Tell 12: balanced to a fault
    "on the one hand", "on the other hand", "there are pros and cons",
]

# Words with an honest literal use. Flag for a look.
SOFT = ["landscape", "navigate", "navigating", "journey", "ultimately", "highlight",
        "enhance", "essential", "vital", "comprehensive", "dive into", "harness",
        "empower", "transform", "revolution", "revolutionize", "supercharge"]

SHAPES = [
    (r"\b(?:it|this|that)(?:'s| is| was|'s) not (?:just |only |about )?[^.?!\n]{1,60}[,;.] ?(?:it|this|that)(?:'s| is| was)\b",
     "\"it's not X, it's Y\" shape"),
    (r"\b(?:is|are|was|were|isn't|aren't) (?:not )?(?:just|only|merely|simply) [^.?!\n]{1,60}[,;.] ?(?:it|this|that|they)(?:'s| is| are|'re)\b",
     "\"is not just X, it's Y\" shape"),
    (r"\bnot (?:just|only|merely) [^.?!\n]{1,60}\bbut\b", "\"not just X but Y\" shape"),
    (r"\bno [a-z]+[,.] no [a-z]+[,.] just\b", "\"no X, no Y, just Z\" shape"),
    (r", (?:highlighting|underscoring|emphasizing|showcasing|reflecting|ensuring|fostering|cementing|solidifying)\b",
     "-ing tail"),
    (r"^\s*[-*]\s*\*\*[^*]+\*\*\s*:", "bullet with bold label and colon"),
]

TRIAD = re.compile(r"\b[a-z'-]+, [a-z'-]+,? and [a-z'-]+\b")
SELF_ANSWER = re.compile(r"(?:^|[.!]\s)((?:[A-Z][a-z']*)(?:\s[a-z']+){0,3}\?)\s+[A-Z][^.?!]{0,40}[.!]")
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿]")
PRAISE_OPEN = re.compile(r"^\s*(?:great|good|excellent|fascinating) (?:question|point|topic)[!.]?\s*", re.I)


def syllables(word):
    word = re.sub(r"[^a-z]", "", word.lower())
    if not word:
        return 0
    n = len(re.findall(r"[aeiouy]+", word))
    if word.endswith("e") and not word.endswith(("le", "ee")) and n > 1:
        n -= 1
    return max(n, 1)


def prose(text):
    plain = re.sub(r"```.*?```", " ", text, flags=re.S)
    plain = re.sub(r"`[^`]*`|\|", " ", plain)
    return re.sub(r"^[#>\-*\d.\s]+", "", plain, flags=re.M)


def sentences(text):
    return [s for s in re.split(r"[.!?]+\s|\n+", prose(text)) if re.search(r"[A-Za-z]", s)]


def grade(text):
    sents = sentences(text)
    words = re.findall(r"[A-Za-z']+", prose(text))
    if not sents or not words:
        return 0.0, 0.0
    syl = sum(syllables(w) for w in words)
    wps = len(words) / len(sents)
    fk = 0.39 * wps + 11.8 * (syl / len(words)) - 15.59
    return round(fk, 1), round(wps, 1)


def fix(text):
    text = re.sub(r"\s*—\s*", ", ", text)
    text = re.sub(r"(?<=\d)–(?=\d)", " to ", text)
    text = re.sub(r"\s*–\s*", ", ", text)
    for a, b in (("“", '"'), ("”", '"'), ("‘", "'"), ("’", "'"),
                 ("…", "...")):
        text = text.replace(a, b)
    text = "\n".join(PRAISE_OPEN.sub("", ln) for ln in text.split("\n"))
    return re.sub(r",\s*,", ",", text)


def check(name, text, max_grade):
    fails, warns = [], []
    triads = 0
    for i, line in enumerate(text.splitlines(), 1):
        low = line.lower()
        for ch, label in HARD_CHARS.items():
            if ch in line:
                fails.append(f"{name}:{i}: {label}")
        for w in BANNED:
            if re.search(r"(?<![a-z])" + re.escape(w) + r"(?![a-z])", low):
                fails.append(f"{name}:{i}: banned \"{w}\"")
        for w in SOFT:
            if re.search(r"(?<![a-z])" + re.escape(w) + r"(?![a-z])", low):
                warns.append(f"{name}:{i}: soft word \"{w}\", keep only if literal")
        for pat, label in SHAPES:
            if re.search(pat, low):
                fails.append(f"{name}:{i}: {label}")
        m = SELF_ANSWER.search(line)
        if m:
            warns.append(f"{name}:{i}: question that answers itself (\"{m.group(1)}\")")
        n = len(TRIAD.findall(low))
        if n:
            triads += n
            warns.append(f"{name}:{i}: group of three, check it is real")
        if EMOJI.search(line):
            warns.append(f"{name}:{i}: emoji")

    words = re.findall(r"[A-Za-z']+", prose(text))
    sents = sentences(text)
    if words and triads / (len(words) / 100) > 1.0 and triads >= 3:
        fails.append(f"{name}: {triads} groups of three in {len(words)} words, a habit")
    lens = [len(re.findall(r"[A-Za-z']+", s)) for s in sents]
    lens = [n for n in lens if n]
    if len(lens) >= 8:
        spread = statistics.pstdev(lens)
        if spread < 3.0:
            warns.append(f"{name}: even rhythm (sentence lengths vary by only {spread:.1f} words). "
                         "Add a very short line and a long one")
    if len(words) >= 80:
        if not re.search(r"\d", text):
            warns.append(f"{name}: no numbers anywhere. Add a real one or a real name")
        if not re.search(r"\b(?:I|I'm|I've|I'd|my|we|our)\b", text):
            warns.append(f"{name}: no first person. Whose voice is this?")
    fk, wps = grade(text)
    if fk > max_grade:
        fails.append(f"{name}: reading grade {fk} is above {max_grade}")
    if wps > 14:
        warns.append(f"{name}: average sentence is {wps} words, aim for under 14")
    return fails, warns, fk, wps


def main():
    args = sys.argv[1:]
    if args and args[0] in ("-h", "--help"):
        sys.exit(__doc__)
    max_grade = 8.0
    if "--grade" in args:
        k = args.index("--grade")
        max_grade = float(args[k + 1])
        del args[k:k + 2]
    do_fix = "--fix" in args
    if do_fix:
        args.remove("--fix")
    sys.stdout.reconfigure(encoding="utf-8")
    inputs = []
    if args:
        for p in args:
            with open(p, encoding="utf-8") as f:
                text = f.read()
            if do_fix:
                fixed = fix(text)
                if fixed != text:
                    with open(p + ".bak", "w", encoding="utf-8", newline="") as f:
                        f.write(text)
                    with open(p, "w", encoding="utf-8", newline="") as f:
                        f.write(fixed)
                    print(f"FIXED {p}: dashes, quotes and openers repaired, old file at {p}.bak")
                    text = fixed
            inputs.append((p, text))
    else:
        sys.stdin.reconfigure(encoding="utf-8")
        text = sys.stdin.read()
        if do_fix:
            text = fix(text)
            print(text)
        inputs.append(("stdin", text))
    bad = False
    for name, text in inputs:
        fails, warns, fk, wps = check(name, text, max_grade)
        for x in fails:
            print("FAIL", x)
        for x in warns:
            print("WARN", x)
        bad = bad or bool(fails)
        print(f"{'FAIL' if fails else 'PASS'} {name}: grade {fk}, {wps} words per sentence, "
              f"{len(fails)} fail, {len(warns)} warn")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
