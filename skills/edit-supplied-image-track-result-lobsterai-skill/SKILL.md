---
name: "Edit a supplied image and track its result with the LobsterAI image-processing skill"
slug: "edit-supplied-image-track-result-lobsterai-skill"
description: "Apply one requested edit to an existing image in LobsterAI, submit the job once, and track it through delivery while preserving the original."
verification: "security_reviewed"
source: "https://github.com/netease-youdao/LobsterAI/blob/781a7aae47b4bbc8e0671a9fd85d5c13b55eddfe/SKILLs/lobsterai-image-processing/SKILL.md"
author: "NetEase Youdao"
publisher_type: "organization"
category: "Image & Creative Automation"
framework: "Custom Agents"
---

# Edit a supplied image and track its result with the LobsterAI image-processing skill

Apply one requested edit to an existing image in LobsterAI, submit the job once, and track it through delivery while preserving the original.

## Prerequisites

LobsterAI desktop app and its native lobsterai_image_generate media bridge; a configured image-editing model supporting the requested operation; access to the source image

## Installation

Install or set up from the source-backed instructions:

Install LobsterAI for macOS or Windows from https://github.com/netease-youdao/LobsterAI/releases or https://lobsterai.youdao.com/#/download-list. Configure a supported image-editing model in the app. Use the bundled lobsterai-image-processing skill by supplying an existing image and requesting one edit; it is agent-routed, not a user slash command. Confirm that the bundled skill and native image tool are present. The verified source revision is 781a7aae47b4bbc8e0671a9fd85d5c13b55eddfe; source build instructions are in that revision’s README.md. Matting requires a compatible model. Follow the app’s charge-confirmation flow.

- Source: https://github.com/netease-youdao/LobsterAI/blob/781a7aae47b4bbc8e0671a9fd85d5c13b55eddfe/SKILLs/lobsterai-image-processing/SKILL.md

## Documentation

- https://github.com/netease-youdao/LobsterAI/blob/781a7aae47b4bbc8e0671a9fd85d5c13b55eddfe/SKILLs/lobsterai-image-processing/SKILL.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/edit-supplied-image-track-result-lobsterai-skill/)
