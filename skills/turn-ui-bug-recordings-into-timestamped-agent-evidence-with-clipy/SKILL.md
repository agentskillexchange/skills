---
name: "Turn UI bug recordings into timestamped agent evidence with Clipy"
slug: "turn-ui-bug-recordings-into-timestamped-agent-evidence-with-clipy"
description: "Capture a narrated UI reproduction locally, then give an agent the transcript, selected frames and timestamps needed to investigate the reported behavior."
github_stars: 2103
verification: "security_reviewed"
source: "https://github.com/clipy-recorder/clipy"
author: "Clipy"
publisher_type: "Organization"
category: "Media & Transcription"
framework: "Multi-Framework"
tool_ecosystem:
  github_repo: "clipy-recorder/clipy"
  github_stars: 2103
  npm_package: "@clipy/cli"
  npm_weekly_downloads: 644
---

# Turn UI bug recordings into timestamped agent evidence with Clipy

Capture a narrated UI reproduction locally, then give an agent the transcript, selected frames and timestamps needed to investigate the reported behavior.

## Prerequisites

Node.js 18.17+, @clipy/cli, platform screen-capture dependencies, local speech model and engine, file-reading agent

## Installation

Install or set up from the source-backed instructions:

Install Node.js 18.17 or newer, then run npm i -g @clipy/cli. For local spoken recording, run clipy models download english-fast and clipy speech install once. Run clipy doctor --local to check platform capture prerequisites. Use clipy record --local --mic --max 120 from a desktop session; give the printed recording.arec path and its referenced assets to the agent. Existing recordings can be imported with clipy context import demo.mov --local.

- Source: https://github.com/clipy-recorder/clipy

## Documentation

- https://github.com/clipy-recorder/clipy#self-hosting

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/turn-ui-bug-recordings-into-timestamped-agent-evidence-with-clipy/)
