# Sound: evidence, numbers and sources

Backs `rules/sound.md`. Three parts: what was measured, what editors say, and where to get sound that is free and safe to post.

## Part 1. What the measurement found

On 2026-11-16, `tools/audio_measure.py` pulled the first 35 seconds of audio from 84 videos: 6 winners and 6 losers in each of seven sub-niches (AI versus, AI news, AI launches, AI prompting, GTA, AAA and trend games, small-channel infotainment). 83 were measured. The audio was deleted after measuring. Raw numbers: `data/sound/measure_2026-11-16.json`.

| Measure | Winners (41) | Losers (42) | Reading |
|---|---|---|---|
| Loudness of the opening | -16.3 LUFS | -17.9 LUFS | Close. The middle half of both groups overlaps: winners -21 to -14, losers -22 to -15 |
| Loud to quiet range | 21.9 dB | 22.8 dB | No difference |
| Steady low end, a rough sign of a music bed | 61% of the time | 44% of the time | The one visible gap |
| Sharp level jumps per 10 seconds | 13.7 | 14.6 | No difference |
| Pauses in 35 seconds | 2 | 3 | No difference |

The honest result: at this level of measurement, the sound of the opening does not separate winners from losers. Loudness, punchiness and pauses are about the same in both groups.

The one gap is the low end. Winners have a steady bass or music bed under the opening more of the time, 61% against 44%. It was higher for winners in 5 of the 7 sub-niches. That fits what the editors say: a bed of music or room tone makes a video feel finished. It is a rough measure. A deep voice can count as bass.

What this means for the user:

- Sound is not why a video wins the click or the first seconds. Idea, title and opening line do that. The earlier playbooks stand.
- Do put a bed under the opening. Dead air under a voice is the one thing losers do more.
- Do not chase loudness. Winners sit near -16 LUFS, and many good videos are quieter than the -14 that YouTube levels to.
- With 6 videos a side, the per-niche numbers are too thin to read. Only the totals are worth trusting.

Limits: 35 seconds only. Rough measures, where speech also counts as a hit. No measure of taste, timing to the picture, or music choice, which are the things editors say matter most. This shows no proof of cause.

## Part 2. What editors say

Read from their own videos with `tools/transcript.py`. Transcripts in `data/sound/`.

Hayden Hillier-Smith (editor for large YouTube channels), "The One Step You're Neglecting In Your Edits"
- "Sound design is severely underappreciated in filmmaking." He rebuilt a John Wick fight's sound from nothing to show it. (0:00)
- Sound from the character's point of view. "We're hearing this through his ears", so the handling of the gun is heard up close. (3:09)
- Match music to the style of the effects. Stylized effects made plain action music "feel out of place". (13:08)
- Drop the music on the crash, bring it back on the next hit, and save the best part of the song for the climax. (15:44)

Herman Huang, "3 Sound Design Secrets That Feel Like CHEATING"
- Layer by frequency. One deeper whoosh "still lacks weight". Low, middle and high layers together make a full sound. (0:51)
- Carve "a pocket in the mid frequencies of your music track" so the voice sits in it. (1:39)
- "Commit to a style instead of mixing random sounds." Sound packs keep a video consistent. (3:25)
- Limit the palette on purpose. In one film he replaced every real sound with nature sounds: coffee grounds became cracking ice. (4:12)
- Ease into a song by reversing its first beat as a riser, and layer risers and swells under music entries and exits. (4:59 to 6:35)

Jacob Nordin, "Sound Design for Cinematic Filmmaking"
- The order: voice first, then music for pace and mood, then ambience, then real effects and foley, then creative effects. (0:52 to 2:28)
- He sometimes finds the music before shooting. (0:52)
- "The absence of sound is just as important as the presence of it." Silence builds contrast and makes the return hit harder. (3:20)
- Pan sounds left and right to match the picture. (5:42)

Film Editing Pro, "How to SOUND DESIGN a Video"
- First pass problems: music that drifts off the mood, no ambience in quiet moments, too little variety. (2:29)
- "Every location in a movie should have ambient sound." (5:02)
- Studio-recorded sounds need the room's reverb to sit in the scene. (7:27)
- Use sound to carry feeling, not only action. A reverberating hit on a box "tells our audience that this box has more severe consequences". (8:15 to 9:53)
- Mix: nothing peaks, dialogue around -12 dB, the loudest steady element. (13:57)

Walter Murch, film editor: emotion is the first test of any cut, ahead of story and rhythm. (from `library/masters.md`)

Where they agree: voice first, a bed under everything, layers for weight, one style per film, silence as a tool, and feeling over realism.

## Part 3. Where to get sound

Checked 2026-11-16. Licence terms change. Read the licence page before a paid or sponsored post.

### Already on the user's PC

- His own library: `the user's own sound library (ask where it is)`. 322 files in folders: whooshes, risers-tension, pops, reveals, ui-ux, camera, money, notifications, mechanical sfx, video games, memes, and more. No music folder.
- The `real-sfx` skill cuts real sounds from a library to a cue list. Its `config.json` points at `...\sfx\ai sfx`, which since 2026-11-16 holds all 252 Earshot sounds, sorted into ten folders with a `README.md` and `_index.json`. Those are code-made. For recorded sounds it should point at `...\Assets_\sfx`. Not changed, because it is his setting. One line to fix.

### Free libraries

| Source | Use in posts | Credit needed | Note |
|---|---|---|---|
| Pixabay | Yes, paid work too | No | Do not resell the file alone |
| Mixkit | Yes | Optional | Music and effects have separate licences |
| Freesound | Depends on each file | CC0 none, CC-BY yes | Never use files marked NC in monetized work |
| YouTube Audio Library | YouTube only | Only on Creative Commons tracks | Not covered for Reels or other platforms |
| Uppbeat free tier | Yes, with a monthly cap | Yes, a set credit line | Check the cap on their site |

From secondary guides, not the licence texts themselves.

### AI-made sound, free and local

| Tool | Makes | Licence | Runs on his PC | Status |
|---|---|---|---|---|
| Earshot, `github.com/Leonxlnx/earshot` | 252 code-made sound effects, new ones by "forge", and a review of a finished video's sound with timed fixes | MIT. Its two models are Apache-2.0 and BSD-3 | Yes, CPU only | Installed, version 0.4.0, checked 2026-11-16. See below. |
| ACE-Step 1.5, `github.com/ACE-Step/ACE-Step-1.5` | Music, with or without vocals | MIT or Apache 2.0, sources differ. Both allow posting | Yes. Base model under 4 GB VRAM. The XL model needs 12 GB with offload | Not installed locally. His `acestep` skill uses a paid RunPod server |
| MOSS-SoundEffect v2.0 | Sound effects from a text prompt | Reported Apache 2.0, not checked at the source | Unknown | Not tried |
| Stable Audio Open | Sound effects and short music from text | Stability Community License: free for people and firms under $1M a year | 6 to 8 GB VRAM reported | Not tried |

### Earshot on the user's PC

Installed as a source clone at `earshot (install from github.com/Leonxlnx/earshot)`, version 0.4.0. Its own health check reports no problems. It is not on the PATH, so call it by its full path:

```bash
earshot sfx list
```

```bash
earshot sfx render whoosh_fast/crisp -o whoosh.wav
```

Tested: `sfx render cut_hit/sub` wrote a clean 0.286 second hit, peak -1.0 dBFS.

The bank has 252 sounds in these groups: click, tap, toggle, hover_tick, ui_pop, pop, drip, notify, typing_key, knock, mallet, pluck, shutter, swipe, swish, whoosh_fast, whoosh_big, riser, reverse_swell, downlifter, sub_drop, cut_hit, impact, glitch, shimmer, logo_sting, plus "pro" versions of many and 15 fitted from CC0 recordings. Each can be changed with `--dur`, `--pitch`, `--peak`, `--weight` and `--seed`.

Works now with no download: `sfx list`, `sfx render`, `sfx check`, `measure`.
Needs a one-time 1.1 GB model download first: `describe`, `match`, `critique`, `timeline`. Run `earshot doctor --fetch` to get them. Not downloaded yet.
Not set up as an MCP server in Claude. The agent calls the program directly.

Earshot says of itself: it makes effects only, no music. It cannot judge taste or emotion. Its blind tests were small.

### AI-made sound, paid or not safe when free

- ElevenLabs (his `sound-effects`, `music` and `elevenlabs` skills): the free plan is for personal use only. A paid plan, from about $6 a month, includes a licence to post. No API key is set on his PC now.
- Meta's MusicGen and AudioGen: weights are non-commercial, from memory, not re-checked. Avoid for posts.

### Order of choice

1. A real sound from his own library.
2. A CC0 or Pixabay sound.
3. An Earshot bank sound, when it is installed.
4. A generated sound, with the licence checked.
5. Music: ACE-Step on his own PC, or Pixabay. YouTube Audio Library only for videos that stay on YouTube.

## Sources

- Loudness: productionadvice.co.uk/youtube-loudness. The -14 LUFS figure is the common working number. YouTube does not publish it.
- Licences: toolradar.com guide to free music and sound effects, vidiq.com on the YouTube Audio Library, costbench.com on ElevenLabs' free plan.
- Earshot: the repo's own README.
- ACE-Step: the repo and its Hugging Face page.
