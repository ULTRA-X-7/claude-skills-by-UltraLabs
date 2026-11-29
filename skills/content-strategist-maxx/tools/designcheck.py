#!/usr/bin/env python3
"""designcheck: find visual AI slop in code-built design and motion.

Reads HTML, CSS, JS, JSX, TSX, SVG and Vue files and flags the defaults from the
slop list in rules/design-process.md: decorative purple-blue gradients, glass
blur, glow, one ease on everything, linear moves, tiny text, emoji, too many
fonts, filler text. It reads code, not pixels. It cannot judge taste. Look at
the real render as well.

Usage: python designcheck.py <file or folder> [more ...]
Exit code 1 if any FAIL.
Created by <your brand>. Free to use, not for sale.
"""
import colorsys
import os
import re
import sys

EXT = (".html", ".htm", ".css", ".scss", ".js", ".jsx", ".ts", ".tsx", ".svg", ".vue")
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿]")
HEX = re.compile(r"#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")


def hue(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hh, s, v = colorsys.rgb_to_hsv(r, g, b)
    return hh * 360, s, v


def cold(h):
    """True for a saturated blue, violet or purple."""
    deg, s, v = hue(h)
    return 215 <= deg <= 300 and s > 0.35 and v > 0.3


def check(path, text):
    out = []

    def add(level, line, msg):
        out.append((level, line, msg))

    lines = text.splitlines()
    eases, fams = [], set()
    for n, ln in enumerate(lines, 1):
        low = ln.lower()
        if "gradient(" in low:
            hx = HEX.findall(ln)
            if len(hx) >= 2 and sum(cold("#" + h) for h in hx) >= 2:
                add("FAIL", n, "purple-blue gradient")
            elif re.search(r"(purple|violet|indigo).*(blue|cyan)|(blue|cyan).*(purple|violet|indigo)", low):
                add("FAIL", n, "purple-blue gradient")
            else:
                add("WARN", n, "gradient: decoration, or does it have a job?")
        if "backdrop-filter" in low and "blur" in low or "backdropfilter" in low:
            add("FAIL", n, "glass blur panel")
        m = re.search(r"(box-shadow|text-shadow|boxshadow|textshadow)\s*[:=]\s*[\"'`]?([^;\"'`]+)", ln, re.I)
        if m:
            v = m.group(2)
            head = re.split(r"#|rgb|hsl", v)[0]
            nums = [float(x) for x in re.findall(r"(?<![\w.])(-?\d+(?:\.\d+)?)(?:px)?(?![\w.%])", head)]
            hx = HEX.findall(v)
            colored = any(hue("#" + h)[1] > 0.4 for h in hx) or re.search(r"rgba?\(\s*(\d+)[, ]+(\d+)[, ]+(\d+)", v) and \
                len(set(re.search(r"rgba?\(\s*(\d+)[, ]+(\d+)[, ]+(\d+)", v).groups())) > 1
            if len(nums) >= 3 and nums[2] >= 16 and abs(nums[0]) <= 2 and abs(nums[1]) <= 2 and colored:
                add("FAIL", n, "glow: colored shadow with no offset")
        if re.search(r"drop-shadow\([^)]*\b0(px)?\s+0(px)?\s+\d{2,}px", low) or "feGaussianBlur".lower() in low and "glow" in low:
            add("FAIL", n, "glow filter")
        if re.search(r"\bparticles?\b|tsparticles|confetti|sparkle", low):
            add("WARN", n, "particles or sparkles")
        for e in re.findall(r"ease-in-out|easeinout|ease-in|ease-out|easein|easeout|cubic-bezier\([^)]*\)|\blinear\b|spring|power\d\.\w+|back\.\w+|expo\.\w+|elastic", low):
            if e == "linear" and "gradient" in low:
                continue
            eases.append((n, e))
        for fs in re.findall(r"font-size\s*:\s*(\d+(?:\.\d+)?)px", low):
            if float(fs) < 11:
                add("FAIL", n, "text at {}px, below 11".format(fs))
        for fam in re.findall(r"font-family\s*:\s*([^;}{]+)", ln, re.I):
            first = fam.split(",")[0].strip().strip("\"'").lower()
            if first and not first.startswith("var(") and first not in ("inherit", "initial"):
                fams.add(first)
        if EMOJI.search(ln):
            add("WARN", n, "emoji: decoration?")
        if "lorem ipsum" in low:
            add("FAIL", n, "filler text")
        if re.search(r"border-left\s*:\s*[3-9]px\s+solid", low):
            add("WARN", n, "left-border accent card")
    if len(eases) >= 4:
        kinds = [e for _, e in eases]
        top = max(set(kinds), key=kinds.count)
        share = kinds.count(top) / len(kinds)
        if share >= 0.7 and top in ("ease-in-out", "easeinout"):
            add("FAIL", eases[0][0], "ease-in-out on {} of {} moves".format(kinds.count(top), len(kinds)))
        elif share >= 0.85:
            add("WARN", eases[0][0], "one curve ({}) on {} of {} moves".format(top, kinds.count(top), len(kinds)))
        lin = [n for n, e in eases if e == "linear"]
        if len(lin) >= 2:
            add("WARN", lin[0], "{} linear moves: on purpose?".format(len(lin)))
    if len(fams) > 2:
        add("WARN", 1, "{} font families: {}".format(len(fams), ", ".join(sorted(fams))[:80]))
    centers = len(re.findall(r"text-align\s*:\s*center", text, re.I))
    aligns = len(re.findall(r"text-align\s*:", text, re.I))
    if aligns >= 4 and centers / aligns >= 0.8:
        add("WARN", 1, "nearly all text centered ({} of {})".format(centers, aligns))
    return out


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    files = []
    for a in args:
        if os.path.isdir(a):
            for root, dirs, names in os.walk(a):
                dirs[:] = [d for d in dirs if d not in ("node_modules", ".git", "dist", "build", "vendor")]
                files += [os.path.join(root, f) for f in names if f.lower().endswith(EXT)]
        else:
            files.append(a)
    fails = warns = 0
    for p in files:
        try:
            text = open(p, encoding="utf-8", errors="replace").read()
        except OSError as e:
            print("SKIP", p, e)
            continue
        for level, line, msg in check(p, text):
            print("{} {}:{}: {}".format(level, p, line, msg))
            fails += level == "FAIL"
            warns += level == "WARN"
    print("{} {} file(s): {} fail, {} warn. This reads code only. Look at the real render too.".format(
        "FAIL" if fails else "PASS", len(files), fails, warns))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
