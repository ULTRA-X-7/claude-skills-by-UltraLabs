# Accuracy: maps, data, physics, real things

Every graphic is a claim. A wrong map, a bar at the wrong height or a ball that falls wrong breaks trust faster than any ugly frame. The user caught all three in the water Short v4 (2026-11-17). These rules exist because of that.

Every agent that draws, animates or builds checks this file before handing work back. A FAIL here means the work does not ship.

## 1. Maps

- **India is always the official outline.** Use `python tools/india_map.py <out.json> --dots N --png check.png`. It uses Natural Earth's India point-of-view boundary: full Jammu and Kashmir, Ladakh and Aksai Chin, plus Andaman and Nicobar and Lakshadweep. Never use a generic world map, a 110m outline or an icon of India. Indian viewers notice at once, and Indian law requires the official map. (DATA: the 110m outline we used cut off the north. Checked side by side, 2026-11-17.)
- **Look at the map before it moves.** Render the outline to a PNG, open it, compare with an official map. Islands present? Northern border complete? Coast detailed enough at the size it is shown?
- **Other countries:** Natural Earth 10m (or 50m when small on screen), never 110m for a hero map. Use the point-of-view file of the country the video is for when one exists (Natural Earth ships IND, PAK, CHN, and others).
- **Markers sit on real coordinates.** Chennai is 13.08 N, 80.27 E. Put the dot there by projection, never by eye.
- **Name the source on screen:** "Map: Natural Earth".

## 2. Data graphics

- **Size is the number.** Bar height, brick count, dot count, circle area: each is proportional to the value, from a zero baseline. Write the scale in code (`px per unit`) and print it in a comment. (STANDARD: Tufte's lie factor.)
- **Unit pictures say their unit.** "1 dot = 1 million people". Then the count must match the claim within 2%.
- **Counters land on the exact number** and hold on it long enough to read: 0.5 s plus 0.3 s per word on the label.
- **Fractions are shown as fractions.** 1 in 4 means exactly every 4th, or 25 of 100, never "roughly a quarter" placed by eye.
- **Time series use the real series.** Warming stripes use the real yearly data, one stripe per year, colours from a fixed diverging scale. No smoothing that is not labelled.
- **A source line on every data frame:** organisation and year, bottom left, at 24 px or more at 1080 wide.
- **Never animate a number up from 0 when 0 is a false story.** Reservoirs were not 100% before; a drain from "59%" (a made-up start) was a mistake in v3 and v4. Show the real before and after, or show only the after.

## 3. Physics

Motion that copies the real world must obey it, or the eye says "fake" without knowing why.

- **Gravity:** a falling thing speeds up: `y = y0 + 0.5 * g * t^2`. Never a linear or ease-in-out fall. At 1080x1920, g of about 2,400 to 3,200 px/s^2 reads as a real object 10 to 30 cm across.
- **Landing:** it squashes or bounces once, then settles. Restitution 0.2 to 0.4 for most objects, near 0 for paper and cloth.
- **Piles and stacks use a physics engine** (matter.js), stepped at a fixed rate, simulated from frame 0 and cached, so every render is identical. Never place "fallen" objects by hand.
- **Liquid:** a surface sloshes as a damped spring (amplitude times `e^(-t/τ)` times `sin(ωt)`, τ about 0.4 to 0.8 s). Draining is fast at first, slower near empty (Torricelli: flow rate goes with the square root of the height).
- **Ripples:** rings expand fast and slow down (`r = R(1 - e^(-kt))`), fade as they grow, and come in groups of 2 to 4 spaced 0.12 to 0.2 s apart.
- **Paper and cards:** land with a short overshoot, rotate a degree or two, and cast a soft contact shadow that tightens as they touch.
- **Camera:** real cameras ease in and out of moves; a handheld feel is noise under 1 px at 2 to 4 Hz, never a wobble.

## 4. Real things

- **Logos, products, places and people are real**, fetched with `tools/fetch_assets.py`, credited in CREDITS.md. Never a stand-in.
- **A photo used as proof shows what the line says.** Pots at a tap are a fair picture of a queue for water; they are not "Chennai, June 2019" unless the photo is. Label it honestly ("water pots at a tap, India").
- **Product UI is the real UI**, rebuilt cleanly from screenshots, not a generic dashboard.

## 5. The check, before every render

Run through this list and write PASS or FAIL for each in the job's REVIEW.md:

1. Every map from the official source, looked at as a PNG.
2. Every data graphic: value, scale, baseline, unit, source line.
3. Every falling, stacking, sloshing or rippling thing: driven by the formulas or the engine above.
4. Every photo: does it show what the words claim? Is it labelled honestly?
5. Every number on screen matches the script and the source.

## Sources

- Natural Earth, admin 0 countries with point-of-view variants (public domain), naturalearthdata.com.
- Edward Tufte, *The Visual Display of Quantitative Information*: graphics must not lie about size (lie factor).
- Survey of India / Government of India rules on the official map in Indian publications (the reason the India-view outline is required).
