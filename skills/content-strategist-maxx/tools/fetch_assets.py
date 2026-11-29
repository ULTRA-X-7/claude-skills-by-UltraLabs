#!/usr/bin/env python3
"""fetch_assets: get real logos and images for a video or design project, with credits.

Sources, all public and checked:
  icon     Simple Icons (CC0 icon set, one-color brand marks, official brand hex)
           https://simpleicons.org
  commons  Wikimedia Commons (logos and photos, each with its own licence)
           https://commons.wikimedia.org
  nasa     NASA Image and Video Library (public domain in most cases)
           https://images.nasa.gov
  url      a direct link to an official press kit or brand page file

Every file lands in <project>/assets/web/ and gets a line in
<project>/assets/web/CREDITS.md: what, from where, licence, author, date.
SVGs are cleaned: scripts, event handlers and outside links removed.

Usage:
  python fetch_assets.py <project> icon claude davinciresolve
  python fetch_assets.py <project> commons "DaVinci Resolve 17 logo" --pick 1
  python fetch_assets.py <project> nasa "Jupiter Juno" --pick 3
  python fetch_assets.py <project> url https://example.com/press/logo.svg --name example-logo
  python fetch_assets.py <project> commons "Venus" --list   (show choices, download nothing)

Created by <your brand>. Free to use, not for sale.
"""
import datetime
import json
import os
import re
import sys
import urllib.parse
import urllib.request

UA = {"User-Agent": "asset-fetch/1.0 (design project tool)"}
MAX_BYTES = 40 * 1024 * 1024
OK_TYPES = ("image/svg+xml", "image/png", "image/jpeg", "image/webp", "image/gif", "video/mp4", "text/plain",
            "application/octet-stream", "text/xml", "application/xml")


def get(url, raw=False):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r:
        ctype = r.headers.get("Content-Type", "").split(";")[0].strip()
        data = r.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("file over 40 MB, skipped: " + url)
    return (data, ctype) if raw else json.loads(data.decode("utf-8"))


def clean_svg(b):
    s = b.decode("utf-8", errors="replace")
    s = re.sub(r"<script[\s\S]*?</script>", "", s, flags=re.I)
    s = re.sub(r"<foreignObject[\s\S]*?</foreignObject>", "", s, flags=re.I)
    s = re.sub(r"\son\w+\s*=\s*(\"[^\"]*\"|'[^']*')", "", s, flags=re.I)
    s = re.sub(r"(href\s*=\s*[\"'])(?!#|data:image/)[^\"']*([\"'])", r"\1#\2", s, flags=re.I)
    return s.encode("utf-8")


def slug(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")[:60] or "asset"


def save(project, name, data, ctype, credit):
    folder = os.path.join(project, "assets", "web")
    os.makedirs(folder, exist_ok=True)
    if ctype not in OK_TYPES:
        raise ValueError("not an image or video (" + ctype + "), skipped")
    ext = {"image/svg+xml": ".svg", "image/png": ".png", "image/jpeg": ".jpg", "image/webp": ".webp",
           "image/gif": ".gif", "video/mp4": ".mp4"}.get(ctype, os.path.splitext(name)[1] or ".bin")
    if data[:5] == b"<?xml" or data.lstrip()[:4] == b"<svg":
        data, ext = clean_svg(data), ".svg"
    base = slug(os.path.splitext(name)[0])
    path = os.path.join(folder, base + ext)
    open(path, "wb").write(data)
    cr = os.path.join(folder, "CREDITS.md")
    if not os.path.exists(cr):
        open(cr, "w", encoding="utf-8").write(
            "# Credits for web assets\n\nKeep this file with the project. Logos are trademarks of their owners: "
            "use them only to name or show the real product, unchanged, and never in a way that suggests the owner "
            "made or backs the video.\n\n| File | What | Source | Licence | Author | Fetched |\n|---|---|---|---|---|---|\n")
    with open(cr, "a", encoding="utf-8") as f:
        f.write("| {} | {} | {} | {} | {} | {} |\n".format(base + ext, credit["what"], credit["source"],
                credit["licence"], credit.get("author", ""), datetime.date.today().isoformat()))
    print("saved", path, "|", credit["licence"])
    return path


def icon(project, names):
    ver = get("https://registry.npmjs.org/simple-icons/latest")["version"]
    meta = {}
    try:
        data = get("https://cdn.jsdelivr.net/npm/simple-icons@{}/data/simple-icons.json".format(ver))
        meta = {slug(i.get("slug") or i["title"]).replace("-", ""): i for i in (data if isinstance(data, list) else data.get("icons", []))}
    except Exception:
        pass
    for n in names:
        url = "https://cdn.jsdelivr.net/npm/simple-icons@{}/icons/{}.svg".format(ver, n)
        try:
            b, ctype = get(url, raw=True)
        except Exception as e:
            print("not found in Simple Icons:", n, "|", e)
            continue
        m = meta.get(n.replace("-", ""), {})
        what = "{} mark, one color{}".format(m.get("title", n), ", brand hex #" + m["hex"] if m.get("hex") else "")
        save(project, n + "-icon.svg", b, "image/svg+xml",
             {"what": what, "source": url, "licence": "CC0 icon drawing (Simple Icons); the mark is a trademark",
              "author": m.get("source", "")})


def commons(project, q, pick, list_only):
    api = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrsearch": q + " filetype:bitmap|drawing", "gsrlimit": 8,
        "prop": "imageinfo", "iiprop": "url|mime|size|extmetadata", "iiurlwidth": 2000})
    pages = sorted(get(api).get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
    rows = []
    for p in pages:
        ii = p["imageinfo"][0]
        em = ii.get("extmetadata", {})
        lic = re.sub("<[^>]+>", "", em.get("LicenseShortName", {}).get("value", "unknown"))
        art = re.sub("<[^>]+>", "", em.get("Artist", {}).get("value", ""))[:60]
        rows.append((p["title"], ii, lic, art))
    for i, (t, ii, lic, art) in enumerate(rows, 1):
        print("{}. {} | {}x{} | {} | {}".format(i, t, ii.get("width"), ii.get("height"), lic, art))
    if list_only or not rows:
        return
    t, ii, lic, art = rows[pick - 1]
    if re.search(r"non-?free|fair use", lic, re.I):
        print("skipped: licence is", lic, "(not free to reuse). Use the owner's press kit instead.")
        return
    url = ii["url"] if ii.get("mime") == "image/svg+xml" else ii.get("thumburl") or ii["url"]
    b, ctype = get(url, raw=True)
    save(project, t.replace("File:", ""), b, ctype or ii.get("mime"),
         {"what": t.replace("File:", ""), "source": ii.get("descriptionurl", url), "licence": lic, "author": art})


def nasa(project, q, pick, list_only):
    d = get("https://images-api.nasa.gov/search?" + urllib.parse.urlencode({"q": q, "media_type": "image"}))
    items = d["collection"]["items"][:8]
    for i, it in enumerate(items, 1):
        m = it["data"][0]
        print("{}. {} | {} | {}".format(i, m.get("title", "")[:70], m.get("nasa_id"), m.get("date_created", "")[:10]))
    if list_only or not items:
        return
    m = items[pick - 1]["data"][0]
    files = get(items[pick - 1]["href"])
    big = [u for u in files if re.search(r"~(orig|large)\.(jpg|png)$", u)] or [u for u in files if u.endswith((".jpg", ".png"))]
    b, ctype = get(big[0].replace("http://", "https://"), raw=True)
    save(project, "nasa-" + m["nasa_id"], b, ctype,
         {"what": m.get("title", ""), "source": "https://images.nasa.gov/details/" + m["nasa_id"],
          "licence": "NASA media, generally public domain; check the page for third-party credit",
          "author": m.get("center", "NASA")})


def direct(project, url, name):
    if not url.startswith("https://"):
        sys.exit("only https links")
    b, ctype = get(url, raw=True)
    save(project, name or os.path.basename(urllib.parse.urlparse(url).path), b, ctype,
         {"what": name or url, "source": url, "licence": "from the owner's site: check its brand or press terms",
          "author": urllib.parse.urlparse(url).netloc})


def main():
    a = sys.argv[1:]
    if len(a) < 3:
        sys.exit(__doc__)
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    pick, list_only, name = 1, "--list" in a, None
    if "--pick" in a:
        k = a.index("--pick")
        pick = int(a[k + 1])
        del a[k:k + 2]
    if "--name" in a:
        k = a.index("--name")
        name = a[k + 1]
        del a[k:k + 2]
    a = [x for x in a if x != "--list"]
    project, kind, rest = a[0], a[1], a[2:]
    if not os.path.isdir(project):
        sys.exit("project folder not found: " + project)
    if kind == "icon":
        icon(project, rest)
    elif kind == "commons":
        commons(project, " ".join(rest), pick, list_only)
    elif kind == "nasa":
        nasa(project, " ".join(rest), pick, list_only)
    elif kind == "url":
        direct(project, rest[0], name)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
