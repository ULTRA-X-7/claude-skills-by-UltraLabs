#!/usr/bin/env python3
"""india_map: an accurate map of India for videos, from the India point-of-view boundary.

Why: the default Natural Earth / most world maps draw India's de facto border and leave out
parts of Jammu and Kashmir, Ladakh and Aksai Chin. Indian law and Indian viewers expect the
official outline. A wrong map of India is an error, not a style choice. Use this file, never
a generic world map, for any India shape.

Source: Natural Earth 10m admin 0 countries, India point of view
(ne_10m_admin_0_countries_ind.geojson, public domain). Includes Andaman and Nicobar and
Lakshadweep.

Usage:
  python india_map.py <out.json> [--dots 1350] [--simplify 2] [--png check.png]

Writes {"outline": [[[lon, lat], ...], ...], "dots": [[lon, lat], ...], "source": ...}.
--dots N   fills the mainland with about N evenly spaced dots (1 dot per million people when N
           is the population in millions).
--png      draws the outline so you can look at it before using it.
Created by <your brand>. Free to use, not for sale.
"""
import json
import math
import os
import sys
import urllib.request

URL = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_admin_0_countries_ind.geojson"
CACHE = os.path.join(os.path.dirname(__file__), "..", "data", "maps", "ne_10m_admin_0_countries_ind.geojson")


def load():
    if not os.path.exists(CACHE):
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        urllib.request.urlretrieve(URL, CACHE)
    g = json.load(open(CACHE, encoding="utf-8"))
    geom = [f for f in g["features"] if f["properties"].get("ADM0_A3") == "IND"][0]["geometry"]
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    return sorted(polys, key=lambda p: -len(p[0]))


def inside(x, y, ring):
    c = False
    j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i]
        xj, yj = ring[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi + 1e-12) + xi:
            c = not c
        j = i
    return c


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        return
    out = a[0]
    opt = lambda k, d: type(d)(a[a.index(k) + 1]) if k in a else d
    n_dots, simp, png = opt("--dots", 0), opt("--simplify", 2), opt("--png", "")
    polys = load()
    outline = [[[round(x, 3), round(y, 3)] for x, y in p[0][::simp]] for p in polys if len(p[0]) >= 8]
    dots = []
    if n_dots:
        main_ring = polys[0][0]
        lo = 0.2, 2.0
        for _ in range(30):  # find the grid step that gives about n_dots points
            step = (lo[0] + lo[1]) / 2
            pts = []
            y = 37.2
            while y > 6.5:
                x = 67.5
                while x < 97.6:
                    if inside(x, y, main_ring):
                        pts.append([round(x, 3), round(y, 3)])
                    x += step
                y -= step
            lo = (step, lo[1]) if len(pts) > n_dots else (lo[0], step)
            dots = pts
            if abs(len(pts) - n_dots) <= n_dots * 0.01:
                break
    json.dump({"outline": outline, "dots": dots, "source": "Natural Earth 10m admin0, India point of view"}, open(out, "w"))
    print(f"rings {len(outline)}, points {sum(len(r) for r in outline)}, dots {len(dots)}")
    if png:
        from PIL import Image, ImageDraw
        im = Image.new("RGB", (900, 1000), "white")
        d = ImageDraw.Draw(im)
        P = lambda lo_, la: ((lo_ - 66) * 28, (38 - la) * 28)
        for r in outline:
            d.polygon([P(*c) for c in r], outline="black", fill=(225, 225, 225))
        for x, y in dots[::3]:
            d.point(P(x, y), fill="red")
        im.save(png)


if __name__ == "__main__":
    main()
