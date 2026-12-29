---
name: "Claude Motion MCP (NENE Video)"
slug: "claude-motion-mcp"
description: "Connect Claude Code, Claude Desktop, and Cursor to the zero-auth remote Streamable HTTP MCP server at https://mcp.nene.video/mcp to preview 60fps motion-graphics storyboards, generate kinetic-text HTML/CSS/JS snippets, and browse NENE Video templates without local Chromium or FFmpeg setup."
github_stars: 0
verification: "listed"
source: "https://github.com/tengbot/claude-motion-mcp-starter"
author: "NENE Studio"
category: "Image & Creative Automation"
framework: "MCP"
tool_ecosystem:
  github_repo: "tengbot/claude-motion-mcp-starter"
  github_stars: 0
---

# Claude Motion MCP (NENE Video)

Use this skill when connecting an MCP-compatible coding agent (Claude Code, Claude Desktop, or Cursor) to the public zero-auth remote Streamable HTTP endpoint at `https://mcp.nene.video/mcp` to plan 60fps launch videos, generate kinetic motion snippets, or inspect browser-ready video templates.

## Overview and Capabilities

The companion MIT starter repository (`https://github.com/tengbot/claude-motion-mcp-starter`) bundles ready-to-use client configurations (`configs/claude_desktop_config.json`, `configs/claude-code.mcp.json`, and `configs/cursor-mcp.json`), a read-only `curl` health check (`probe_mcp.sh`), and structured JSON storyboard examples (`examples/saas-launch-storyboard.json` and `examples/data-chart-storyboard.json`).

The remote endpoint (`https://mcp.nene.video/mcp`, `nene-video-mcp` v1.3.0) runs with `auth: "none"` and `readOnly: true`, exposing five tools for planning and previewing motion graphics:

1. `generate_free_preview_image` — preview frame concept generation.
2. `preview_motion_storyboard` — structured multi-shot 60fps launch-video storyboard planning.
3. `generate_motion_snippet` — HTML/CSS/JS snippet generation for effects such as `kinetic_text`.
4. `list_nene_templates` — catalog lookup for live browser templates including `skyline-depth-type`, `liquid-glass-coverflow`, and `split-blinds-reveal`.
5. `remake_from_videomd` — storyboard adaptation from structured video markdown.

## Workflow and Plan Boundaries

- **Health check first**: Run `chmod +x probe_mcp.sh && ./probe_mcp.sh` to confirm the public read-only endpoint returns `HTTP 200` before updating client configs.
- **Zero local heavy dependencies**: Planning, template discovery, and snippet generation run through the remote MCP server without installing local Chromium or FFmpeg.
- **Browser studio & pricing**: The companion web studio at `https://nene.video/claude-motion` supports free local previews and quick edits (`0` credits), while optional cloud rendering uses one-time credit packs (`https://nene.video/pricing`) with no recurring subscription required.
- **Security**: The endpoint is read-only and requires no API keys or bearer tokens. Never commit personal tokens or secrets into MCP configuration files.

## Installation

Install or set up from the source-backed starter repository:

### Claude Code

```bash
claude mcp add --transport http nene-video https://mcp.nene.video/mcp
```

### Claude Desktop and Cursor

Clone the MIT starter repository and copy the matching client configuration file:

```bash
git clone https://github.com/tengbot/claude-motion-mcp-starter.git
cd claude-motion-mcp-starter
chmod +x probe_mcp.sh && ./probe_mcp.sh
```

- Copy `configs/claude_desktop_config.json` into your Claude Desktop configuration path (`~/Library/Application Support/Claude/claude_desktop_config.json` on macOS).
- Copy `configs/cursor-mcp.json` to `.cursor/mcp.json` in your workspace.

### OpenClaw

```bash
clawhub install claude-motion-mcp
```

### Direct repo/manual install

```bash
git clone https://github.com/agentskillexchange/skills.git
cp -R skills/skills/claude-motion-mcp ~/.agent-skills/claude-motion-mcp
```

### Optional Third-Party Installer

The `skills` npm package is maintained by Vercel Labs / third parties, not AgentSkillExchange. Pin the package version and pass the exact `name` from `SKILL.md` as one shell-quoted argument.

```bash
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --skill 'Claude Motion MCP (NENE Video)'
```
