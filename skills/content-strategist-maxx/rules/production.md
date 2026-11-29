# Production: how the team works like a top agency

For any job bigger than one caption: a video, a Reel, a launch film, a campaign. The producer runs it, the creative director guards the bar, specialists make the work, and the user signs off at four gates. Nothing reaches the user below the quality bar.

## The honest part first

Subagents cannot talk to each other or to the user. The team works because of one shared file and one producer:

- Every job has one job file, `JOB.md`, made by `tools/new_job.py`. Every agent reads all of it and writes only its own section.
- The producer is the main Claude session running this skill. It calls each agent with the job file, writes the result back, asks the user at the gates, and moves the job forward.
- An agent that returns questions has not failed. The producer asks the user, writes the answers into `JOB.md`, and calls the agent again.

## The roles

| Role | Who | Owns | Never does |
|---|---|---|---|
| Producer | main session | the job file, the order, the schedule, the gates with the user | judge taste alone |
| Creative director | `creative-director` | the idea and the bar; reviews every stage; can send work back | make the work |
| Strategist | `content-strategist` | angle, format, who it is for, the number that means success | write the script |
| Writer | `story-narrative`, `reels-strategist`, `story-copy` | script, timing, words on screen, caption | design |
| Packaging | `story-packaging`, `thumbnail-strategist`, `thumbnail-designer` | title, hook, cover, thumbnail | |
| Art director | `graphic-designer` | style frames, the look, type and color | animate before the look is approved |
| Motion | `motion-designer`, `saas-animator`, `animator` | animatic, animation, camera | change the approved look |
| Sound | `sound-designer` | voice plan, music, effects, mix | |
| Editor and QC | `story-editor` plus the checks below | words, facts, technical quality | approve its own work |
| Analyst | `story-growth` | numbers after 7 days | |

## The stages

Each stage ends with a creative director review. Four stages also end with the user (G1 to G4). Work that fails a review goes back with the reasons written in `JOB.md`. Two internal rounds at most, then the producer shows the user the problem instead of a third try.

| # | Stage | Who | Output in JOB.md | Done when |
|---|---|---|---|---|
| 0 | Intake | producer | brief: the five questions in SKILL.md plus the design questions in `rules/design-process.md` | no unanswered question that changes the work |
| 1 | Strategy | strategist | angle, format, proof it works (DATA or EXPERT), success number | CD signs |
| 2 | Concepts | CD with art director and writer | three directions (safe, bold, wild), each with a named style from `library/motion-styles.md`, two references, one line on the feeling | **G1: The user picks one** |
| 3 | Script and package | writer, packaging, in parallel | timed script, title, hook, cover; story-editor gate passed | **G2: The user approves the script** |
| 4 | Look and animatic | art director, motion, sound, in parallel | 3 to 5 style frames at full size; an animatic (stills timed to a scratch voice) that hits the pacing targets in `library/motion-benchmarks.md`; sound sheet | **G3: The user approves the look and the timing** |
| 5 | Production | motion, sound | the build; real assets with `CREDITS.md`; final voice and music | everything in the animatic is built |
| 6 | QC | editor and CD | every check below passes; scorecard 4 or more in every area | CD signs |
| 7 | Delivery | producer | the delivery package below | **G4: The user signs off** |
| 8 | Learn | analyst, producer | The user's reactions through the `feedback` skill; numbers at 7 days | written to the library |

Stages 3 and 4 overlap where they can: the cover and the style frames share one look, and the sound sheet starts from the script.

## The creative director's review

At every stage the CD answers, in `JOB.md`:

1. Does this serve the one idea in the brief? Quote the brief.
2. Is it the named style done well, or the cheap version? Use the style's cheap list.
3. Would it stand next to the two references? Say where it falls short.
4. Anything from the user's banned list or the slop list?
5. Verdict: SHIP, FIX (with the exact fixes), or KILL (with a better direction).

The CD reviews; it does not redesign. A FIX names what is wrong and why, and the specialist fixes it.

## QC checks (stage 6)

| Check | Tool | Pass |
|---|---|---|
| Words | `tools/slopcheck.py` on script, captions, on-screen text | PASS, grade 6 or under |
| Facts | by hand, every number with a source in `JOB.md` | every claim sourced |
| Visual slop | `tools/designcheck.py <project>` for code-built work | no FAIL |
| Framework | `npx hyperframes check` for HyperFrames work | no errors |
| Pacing | `tools/measure_film.py <render> --words <transcript>` | inside the style's ranges in `library/motion-benchmarks.md`, or a written reason |
| Loudness | `measure_film` or ffmpeg ebur128 | about -14 LUFS, true peak under -1 dB |
| Safe zones | framework check or a screenshot against the app UI | all text inside the platform band |
| Real device | render viewed at phone size | scorecard filled in |
| Scorecard | `rules/design-process.md`, eight areas | 4 or more everywhere, or the user told why |

## The delivery package (stage 7)

In the job's `deliver/` folder:

- the master file at full quality, named `<job>_v<n>.mp4`
- the cover image at the platform's size
- the caption text, with the credits line
- captions as `.srt` when there is speech
- `CREDITS.md` for every outside asset
- `REVIEW.md`: the scorecard, the measured numbers, what only the user can judge
- the project files, so any later change is quick

## Rules that keep it top tier

- One job file. If it is not in `JOB.md`, it did not happen.
- Every decision has an owner and a reason in the log.
- Real material only: real product, real footage, real numbers. `tools/fetch_assets.py` for logos and images.
- Measure, don't guess: pacing against benchmarks, loudness against targets.
- Never show the user work the CD has not signed.
- After the first "I don't like it", stop. Pin the gap with one question or three stills before building again.
- Every pick, rejection and reaction from the user goes to the `feedback` skill.
