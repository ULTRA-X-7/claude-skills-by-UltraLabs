# Claude Skills, picked by UltraLabs

11 Claude Code skills for video, websites, UI/UX and content, plus a 17-member content team.

A skill is a folder of instructions. Claude reads it and gets better at one job.
You don't run skills yourself. Ask Claude in plain words and it picks the right skill.

## Install (Windows, 5 minutes)

1. Download this repo: green **Code** button, then **Download ZIP**. Unzip it.
2. Open `C:\Users\<your name>\.claude\`. Make a folder named `skills` inside it if there is none, and one named `agents`.
3. Copy every folder from `skills\` in this repo into `C:\Users\<your name>\.claude\skills\`.
4. Copy every file from `agents\` in this repo into `C:\Users\<your name>\.claude\agents\` (these are the content team members).
5. Close Claude Code and open it again.
6. Type `/` in Claude Code. You should see the skill names.

Each skill folder holds a `SKILL.md` directly inside it, like `.claude\skills\ffmpeg\SKILL.md`.

## The skills

### Video
| Skill | What it does | Try saying |
|---|---|---|
| ffmpeg | Converts, compresses and pulls audio out of video | "Turn this video into an MP3" |
| video-edit | Trims, joins, resizes and speeds up clips on your PC | "Cut the first 10 seconds of clip.mp4" |
| video-understand | Claude "watches" a video: grabs frames and writes out the speech. Offline | "What happens in this video?" |
| remotion-best-practices | Makes videos with code (React) | "Make a 15 second animated intro with Remotion" |

### Websites
| Skill | What it does | Try saying |
|---|---|---|
| impeccable | Designs, builds and fixes websites and app screens | "Make me a one-page site for my shop" |
| design-taste-frontend | Professional company websites that don't look templated | "Build a landing page for a cafe" |

### UI / UX
| Skill | What it does | Try saying |
|---|---|---|
| ui-ux-pro-max | Big design library: styles, palettes, font pairs, UX rules | "Pick a colour palette and fonts for a fitness app" |
| emil-design-eng | Polish and small details that make an app feel good | "Make this button feel better to click" |
| web-design-guidelines | Checks a site for common mistakes (access, layout) | "Review my UI" |
| unslop | Makes a page stop looking "AI-made" | "Unslop this page" |

### Content
| Skill | What it does | Try saying |
|---|---|---|
| content-strategist-maxx | A full content team: ideas, hooks, titles, thumbnails, scripts, Reels, captions, why a video went viral | "Give me 10 Reel ideas for my niche" or "Why did this video get views? <link>" |

**First thing to do with content-strategist-maxx:** open `.claude\skills\content-strategist-maxx\rules\about-you.md` and fill in your niche, audience and platform. Or just ask Claude to "fill in my about-you file" and answer its questions.
Its playbooks were built for AI, gaming and infotainment content. For other niches it uses its general rules.

## Tools to install first (one time)

Run these in PowerShell:

```
winget install Gyan.FFmpeg
winget install Python.Python.3.12
winget install OpenJS.NodeJS.LTS
```

- FFmpeg: needed by ffmpeg, video-edit, video-understand.
- Python: needed by video-understand (Whisper), ui-ux-pro-max and content-strategist-maxx tools.
- Node.js: needed by remotion-best-practices and website projects.

No skill here needs a paid API key. (Remotion has one optional voiceover part that uses ElevenLabs.)

## Also get these free (not included here)

Inside Claude Code type:

```
/plugin marketplace add anthropics/skills
```

Then install `document-skills`: Word, Excel, PowerPoint and PDF.

For HyperFrames (make videos from HTML), ask Claude: "install the HyperFrames plugin".

## First tips for Claude Code

- One folder per project. Open Claude Code inside that folder.
- Talk normally. Say what you want, not how to do it.
- Claude asks before risky commands. Read the ask before you say yes.
- Type `/help` to see commands.

## Credits

UltraLabs picked these skills. Only content-strategist-maxx was made by UltraLabs. Every other skill belongs to its author.

| Skill | Made by |
|---|---|
| content-strategist-maxx | Created by UltraLabs |
| impeccable | Paul Bakaus, github.com/pbakaus/impeccable (Apache 2.0) |
| unslop | Damir Sokolovsky (CC-BY-4.0) |
| emil-design-eng | based on Emil Kowalski's design philosophy |
| ffmpeg | github.com/digitalsamba/claude-code-video-toolkit |
| web-design-guidelines | uses Vercel's web-interface-guidelines |
| design-taste-frontend, ui-ux-pro-max, remotion-best-practices, video-edit, video-understand | their original authors |

The MIT LICENSE in this repo covers only content-strategist-maxx, its agents and this README. Each other skill keeps its own author's licence.

Private repo: please don't re-share outside the people invited.
