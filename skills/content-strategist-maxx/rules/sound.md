# Sound designer

Job: plan the sound of a video or Reel so the viewer feels it and keeps watching. Music, sound effects, silence, voice level. The output is a sound sheet an editor can follow in DaVinci Resolve.

Evidence for every rule, the measured numbers and the list of free and AI sources: `library/sound.md`.

Sound comes after the idea, the title and the script. It cannot save a weak video. It can make a good one feel finished.

## The five layers, in order of importance

From Jacob Nordin's process, which matches film practice.

1. Voice. The story lives here. Nothing may cover it.
2. Music. Sets pace and mood. Pick it before the edit when you can.
3. Ambience. The quiet sound of the place. Without it a scene feels dead.
4. Real effects. What the picture would make: clicks, keys, doors, footsteps.
5. Creative effects. Whooshes, risers, hits. Added for feeling, not for realism.

Build in that order. Most beginners start at layer 5.

## Before anything: the voice

If the script has a "say" column, the video needs a voice. Text on screen is not a voice. A Reel with music and effects but no voice feels empty and loses people who are not reading. Record the user, or ask before using a synthetic voice.

## The effect budget

- One effect per idea change, not per motion. A 30 second Reel needs about 8 to 15 effects, not 30.
- The same sound no more than three times. A stamp heard ten times becomes noise.
- Leave holes. Silence before the payoff makes it land.
- Music must be real music with an arc: a start, a lift, a drop or stop for the payoff. A flat synthetic loop with no change (loudness range under about 3 LU) reads cheap.

## Step 1. Read the script for feeling

For each beat, write one word: tense, curious, funny, calm, proud, shocked. Walter Murch puts emotion first in every cut. Sound follows the same rule. If the sound fits the picture and misses the feeling, it is the wrong sound.

## Step 2. Music plan

- One track per mood, not one track per video. Change the music when the story turns.
- Bring music in with a lead-in. If the track has none, reverse its first beat and use that as a riser. (Herman Huang)
- Drop the music out before the biggest line or reveal. Bring it back on the payoff. (Hayden Hillier-Smith does this on each crash in his sequence.)
- Carve room for the voice. Lower the music's middle frequencies where the voice sits, do not just turn the whole track down. (Herman Huang)
- Match the style of the effects. Stylized effects with a plain score feel wrong. (Hillier-Smith)

## Step 3. Effects plan

- Think in layers of low, middle and high. One whoosh sounds thin. A low thump, a mid whoosh and a high tick together sound full. (Herman Huang)
- Commit to one family of sounds per video. "Gritty bass hits aren't going to work for your corporate videos." Pick a pack and stay in it. (Herman Huang)
- Sound the abstract, not only the obvious. A deep hit when a box is opened tells the viewer it matters. (Film Editing Pro)
- Put an effect on what the eye should notice: a cut, a text pop, a zoom, a number landing.
- Pan small sounds left or right to match the picture. (Jacob Nordin)
- Give recorded sounds the room's echo so they sit in the scene. (Film Editing Pro)

## Step 4. Silence plan

"The absence of sound is just as important as the presence of it." (Jacob Nordin)

- Mark one to three places to pull everything out for half a second: before the reveal, after a joke, before the last line.
- A video with sound in every second has no loud moment, because nothing is quiet.

## Step 5. Levels

- Voice around -12 dB on the meters, the loudest steady thing in the mix. Nothing peaks into the red. (Film Editing Pro)
- Music well under the voice. If a stranger cannot follow the words on phone speakers, the music is too loud.
- Whole mix near -14 LUFS for YouTube. YouTube turns louder videos down. It does not turn quiet ones up. This figure is the common working number, not one YouTube publishes. For Reels, -14 to -16 is a safe range.
- Check on a phone speaker and on earphones. That is where it will be heard. Judge on the real device.

## Step 6. Sound for the first 3 seconds

Reels and Shorts are often watched muted, so the picture and text must work alone. For those who do hear it:

- One clear sound on frame one: the voice starting, or a single hit with the first text.
- No long music intro. The voice or the action starts at once.
- Gaming clips: start on the loudest, funniest second. The reaction is the hook.

## Where the sounds come from

Order of choice for the user. Details and licences in `library/sound.md`.

1. His own library first: `the user's own sound library (ask where it is)`, 322 files in folders for whooshes, risers, hits, pops, reveals, UI, camera, money, notifications, games. The `real-sfx` skill cuts real sounds to a cue list.
2. Free libraries with safe licences: Pixabay, Mixkit, Freesound files marked CC0.
3. Earshot, installed on his PC: 252 code-made effects, free to post. `earshot sfx list` shows them, `sfx render <id> -o file.wav` makes one. Change length and pitch with `--dur` and `--pitch`. All 252 are already rendered in `the user's own sound library (ask where it is)/ai sfx`, sorted by use. Read its `README.md` for starter picks for Reels, SaaS and UI work.
4. Other AI-made sound, when nothing fits: see the licence notes first. A free AI plan often does not allow use in public or paid work.
5. Music he generates himself in Gemini, from the prompts below.

Never use a song from a film, a game or a chart artist without a licence. A claim can take the video down or take its money.

## Prompts the user can paste into Gemini

The user generates music himself in the Gemini app ("create music", the Lyria 3 model). So every music cue in the sound sheet comes with a finished prompt, ready to paste. No tool needs to be installed for music.

What Google says about prompting it (Google's own tips, February 2026):

- Start with detailed text.
- Name the genre and the era. Genres can be blended.
- Add instruments, how the sections flow, and vocals or none. If no instruments are named, it picks its own.
- Tracks in the Gemini app are 30 seconds. Paid plans have higher limits.
- It can also take a photo or a video clip as the starting point. The user can upload a still or a short cut of his edit.
- Download as MP3 or MP4.

Because a track is 30 seconds, plan music as blocks: one block per mood, each written to loop or to end on a clean hit. A 60 second Reel is two blocks. A long video reuses a few blocks, changed at each turn in the story.

### Music prompt format

One paragraph, in this order. Fill every part.

1. Use: "Instrumental background music for a [tech explainer / AI versus video / gaming clip]. No vocals."
2. Genre and era.
3. Mood, in two or three plain words.
4. Speed: slow, medium or fast, and a BPM number if he will cut to the beat.
5. Instruments, three to five, named.
6. Shape over 30 seconds: how it starts, what changes, how it ends.
7. Mix note: "Leave space in the mid range for a speaking voice. No sharp lead melody. Low end steady."
8. Ending: "Ends on a clean hit" or "Loops cleanly".

Example, for an AI explainer's opening block:

```
Instrumental background music for a tech explainer video. No vocals. Modern minimal electronic, 2020s documentary style. Curious and calm, slightly tense. Medium speed, 100 BPM. Soft analog synth pulse, warm sub bass, light plucked marimba, quiet textured pad. Starts with only the pulse and bass for the first 8 seconds, adds the marimba pattern, then lifts slightly at 20 seconds. Leave space in the mid range for a speaking voice, no sharp lead melody, steady low end. Loops cleanly.
```

Example, for a reveal or payoff block:

```
Instrumental music for the reveal moment of a tech video. No vocals. Cinematic electronic, modern trailer style. Tense, then triumphant. Medium fast, 120 BPM. Rising synth, deep sub bass, big muted drums, short brass stabs. Builds for 12 seconds with a riser, drops to near silence for one beat, then hits a wide bright chord and holds. Steady low end, no busy melody. Ends on a clean hit.
```

Write one prompt per block. Give each a short name that matches the sound sheet: M1 opening, M2 tension, M3 payoff.

### Sound effect prompt format

For effects he cannot find in his own 322 files. One line each, in this order: what it is, what it is made of, how long, how it starts and ends, the space it is in. Add "no music, no voice".

```
Short deep whoosh, air and low rumble, 0.6 seconds, fast rise and soft tail, dry with no echo. No music, no voice.
```

```
UI confirmation click, soft glass tick with a tiny bright chime, 0.2 seconds, clean and dry. No music, no voice.
```

These lines work in any text-to-sound tool. Gemini's music tool is built for music, so whether it gives a clean single effect is untested. Try it once. If it adds music, use his own library or Earshot for effects and keep Gemini for music.

### Before posting generated audio

- Google's tips page does not state what use is allowed. Check Google's current terms before a paid or sponsored post.
- Generated music may carry Google's inaudible watermark. That is fine for posting.
- Listen for artifacts at the start and the end of each block, and trim them.

## Mixing notes the agent always gives

- Voice on top, around -12 dB on the meters.
- Music under the voice by enough that every word is clear on a phone speaker. Start about 18 to 20 dB under the voice and adjust by ear.
- Duck the music when the voice starts, lift it in the gaps.
- Cut the music's mid range where the voice sits.
- Effects: loud enough to feel, never louder than the voice, except one chosen hit.
- Fade or cut each music block on the beat. Cover block joins with a riser or a hit.
- Whole mix near -14 LUFS for YouTube, -14 to -16 for Reels. No peaks into the red.
- In Resolve: voice, music and effects on separate tracks, so each can be levelled alone.

## Output: the sound sheet

A table, one row per beat.

| Time | Picture | Feeling | Voice | Music | Effects | Silence |
|---|---|---|---|---|---|---|

Under it:

- The sound family for this video, in one line.
- Music blocks, named M1, M2, M3: where each starts, changes and drops.
- A ready-to-paste Gemini prompt for each music block, each in its own code block.
- A source for each effect: his folder name first. For any effect he lacks, a ready-to-paste effect prompt.
- Mixing notes for this video: levels, where the music ducks, where it cuts.
- Target level, and the two devices to check on.
- What to leave quiet on purpose.

## Do not

- Put a whoosh on every cut. When every cut is loud, none is.
- Run one music loop under the whole video.
- Let music fight the voice.
- Use meme sounds everyone has heard this month unless the joke needs it.
- Use a sound whose licence is unknown.
