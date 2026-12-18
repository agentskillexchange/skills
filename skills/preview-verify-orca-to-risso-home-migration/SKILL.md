---
name: "Preview and verify an Orca-to-Risso home migration"
slug: "preview-verify-orca-to-risso-home-migration"
description: "Preview and review Risso’s own Orca home migration, preserve conflict backups, and verify saved sessions before retiring the old installation."
github_stars: 491
verification: "security_reviewed"
source: "https://github.com/echoVic/risso"
author: "echoVic"
publisher_type: "community"
category: "Developer Tools"
framework: "Custom Agents"
tool_ecosystem:
  github_repo: "echoVic/risso"
  github_stars: 491
  npm_package: "@blade-ai/risso"
  npm_weekly_downloads: 4592
---

# Preview and verify an Orca-to-Risso home migration

Preview and review Risso’s own Orca home migration, preserve conflict backups, and verify saved sessions before retiring the old installation.

## Prerequisites

Risso 0.6.3 CLI, existing echoVic Orca home, Node.js >=16 for npm launcher

## Installation

Install or set up from the source-backed instructions:

Requires Node.js >=16 for the npm launcher and a supported macOS/Linux/Windows ARM64 or x64 platform. Install the verified upstream package with npm install -g @blade-ai/risso@0.6.3. Existing Orca users should retain their old install until the migration and session checks succeed. No DeepSeek API call is needed to preview migration; subsequent model-backed sessions require operator-configured credentials.

- Source: https://github.com/echoVic/risso

## Documentation

- https://github.com/echoVic/risso/blob/v0.6.3/README.md#migrating-from-orca

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/preview-verify-orca-to-risso-home-migration/)
