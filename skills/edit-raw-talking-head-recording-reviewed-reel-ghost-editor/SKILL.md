---
name: "Edit a raw talking-head recording into a reviewed reel with Ghost Editor"
slug: "edit-raw-talking-head-recording-reviewed-reel-ghost-editor"
description: "Select sentence takes, plan face-aware captions and motion, review a preview, and render one vertical reel through the Ghost Editor skill."
github_stars: 1471
verification: "security_reviewed"
source: "https://github.com/kurbaitaev/ghost-editor"
author: "kurbaitaev"
publisher_type: "individual"
category: "Media & Transcription"
framework: "Claude Code"
tool_ecosystem:
  github_repo: "kurbaitaev/ghost-editor"
  github_stars: 1471
---

# Edit a raw talking-head recording into a reviewed reel with Ghost Editor

Select sentence takes, plan face-aware captions and motion, review a preview, and render one vertical reel through the Ghost Editor skill.

## Prerequisites

Claude Code on an Apple silicon Mac, Git, Homebrew, FFmpeg with libvpx/libass, Node.js 18+, Python, Whisper, OpenCV, upstream HyperFrames renderer; optional Gemini API access for frame checks

## Installation

Install or set up from the source-backed instructions:

On an Apple silicon Mac, create the skill parent with mkdir -p ~/.claude/skills, then clone https://github.com/kurbaitaev/ghost-editor into ~/.claude/skills/ghost-editor. Follow docs/INSTALL.md: run bash ~/.claude/skills/ghost-editor/scripts/doctor.sh, resolve missing core dependencies, run python3 ~/.claude/skills/ghost-editor/scripts/library_restore.py, and repeat doctor.sh. Start a new Claude Code session and ask: Edit ~/Downloads/my-video.mov into a reel in Clean OS. Gemini-assisted frame checks require separate authorization for frame transmission. Zernio account connection is unnecessary for editing. Codex linking is documented upstream but less tested.

- Source: https://github.com/kurbaitaev/ghost-editor

## Documentation

- https://github.com/kurbaitaev/ghost-editor/blob/main/SKILL.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/edit-raw-talking-head-recording-reviewed-reel-ghost-editor/)
