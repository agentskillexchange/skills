---
name: "App Ad Video Creator"
slug: "app-ad-video-creator"
description: "Turn an app's screenshots and logo into a portrait 9:16 animated story video ad with voiceover, music and sound effects in the app's own brand, rendered locally with Python and ffmpeg. Use for app promo videos, reels and shorts. Built by PostDovo (https://postdovo.com)."
verification: "listed"
source: "https://github.com/postdovo/agent-skills/tree/main/app-ad-video-creator"
category: "Image & Creative Automation"
framework: "Claude Code"
---

# App Ad Video Creator

App Ad Video Creator is an open-source (MIT) agent skill from [PostDovo](https://postdovo.com) that produces a finished portrait 9:16 animated story video ad for a mobile or web app from the app's own screenshots and logo. It reads the brand colors and typography from the uploaded assets, writes a short ad script, records a voiceover with a local text-to-speech model, adds generated music and sound effects, animates the screenshots into a sequence of story scenes, and renders an MP4 sized for Reels, TikTok and YouTube Shorts.

Use this skill when someone asks for a video ad, promo video, reel or short for an app or product, even before they have uploaded any files. The skill first asks for the screenshots and logo, then plans the scenes, then renders and checks frames from the final video before handing it back.

The work runs on the user's machine with `python3` and `ffmpeg`. The Python scripts call ffmpeg with fixed argument lists and never go through a shell. They download Google Fonts from the npm registry and the Kokoro voice model from GitHub over HTTPS with certificate checking, and provide explicit installation guidance for selected missing dependencies. Install all packages listed in the one-time setup before running the scripts.

## Installation

### Claude Code

```bash
npx skills@1.5.7 add postdovo/agent-skills --skill app-ad-video-creator -a claude-code -y
```

### OpenClaw

```bash
clawhub install app-ad-video-creator
```

### Direct repo/manual install

```bash
git clone https://github.com/postdovo/agent-skills.git
mkdir -p ~/.claude/skills
cp -R agent-skills/app-ad-video-creator ~/.claude/skills/app-ad-video-creator
```

### One-time setup

```bash
python3 -m pip install -q numpy pillow scipy kokoro-onnx soundfile certifi
ffmpeg -version | head -1
```

## Documentation

- https://github.com/postdovo/agent-skills/tree/main/app-ad-video-creator
- https://github.com/postdovo/agent-skills
