---
name: "Cublet"
slug: "cublet"
description: "MIT-licensed macOS disk space diagnosis and cache-reclamation skill backed by Cublet Cleaner MCP. Safely inspects System Data, Xcode, Docker, and AI tool caches on APFS volumes before reclaiming verified rebuildable files."
verification: "listed"
source: "https://github.com/Undertone0809/Cublet"
category: "Developer Tools"
framework: "Claude Code"
tool_ecosystem:
  github_repo: "undertone0809/cublet"
---

# Cublet

Cublet (`https://cublet.cc`) is an open-source (MIT) macOS disk space analyzer and cleaner written in Rust and Electron with a built-in local MCP server and coding-agent skill (`skills/cublet/SKILL.md`).

## What This Skill Covers

- **Bounded disk diagnosis**: Run bounded APFS scans to pinpoint System Data growth, Xcode derived data, Docker layers, package caches, and AI model/tool caches.
- **Safe cache reclamation**: Separate verified rebuildable caches from user data, check APFS purgeable/available space before and after cleanup, and avoid blind recursive shell deletes.
- **MCP setup & troubleshooting**: Configure Cublet Cleaner MCP for Claude Code, Codex, Cursor, and other MCP clients.

## Install

```bash
npx skills add Undertone0809/Cublet
```

Source repository: https://github.com/Undertone0809/Cublet/tree/main/skills/cublet
Website & docs: https://cublet.cc/

## Installation

No source-backed install or usage instructions could be extracted automatically. Review the upstream project before running this skill in a sensitive workflow.

- Source: https://github.com/Undertone0809/Cublet
