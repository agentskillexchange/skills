---
name: "MCP Config Guard"
slug: "mcp-config-guard"
description: "Audit MCP configuration files (.mcp.json, .cursor/mcp.json, .vscode/mcp.json, claude_desktop_config.json, mcp.yaml) and AI agent rules (AGENTS.md, .cursorrules) for hardcoded secrets, unpinned packages, insecure HTTP endpoints, and prompt-injection patterns using CraftCamp1/mcp-config-guard (16 rules, SARIF 2.1.0, GitHub Action)."
verification: "listed"
source: "https://github.com/CraftCamp1/mcp-config-guard"
category: "Security & Compliance"
framework: "Claude Code"
---

# MCP Config Guard

This skill runs read-only security and reliability audits on repository MCP configurations (`.mcp.json`, `.cursor/mcp.json`, `.vscode/mcp.json`, `claude_desktop_config.json`, `mcp.yaml`) and AI agent instruction files (`AGENTS.md`, `.cursorrules`) using the MIT-licensed, zero-dependency `CraftCamp1/mcp-config-guard` CLI and GitHub Action (`v1.1.2`).

It checks 16 rules (`MCP001`–`MCP016`) covering hardcoded secrets, unpinned `npx`/`uvx` commands, plain HTTP remote endpoints, missing timeouts, and prompt-injection markers. It supports JSON and SARIF 2.1.0 output for GitHub Code Scanning, inline PR annotations, and opt-in `--fix` remediation for safe rules.

Use this skill when auditing MCP setups before sharing a repo or adding PR security checks. Do not run `--fix` unless the user explicitly approves modifying config files.

## Installation

### Run locally from pinned commit SHA (`v1.1.2`)

```bash
(
  GUARD_DIR="$(mktemp -d)" && \
  trap 'rm -rf -- "$GUARD_DIR"' EXIT && \
  git init -q "$GUARD_DIR" && \
  git -C "$GUARD_DIR" fetch --depth 1 https://github.com/CraftCamp1/mcp-config-guard.git bd05cdcf1683d248ff89bbcd27da69cb03f54003 && \
  git -C "$GUARD_DIR" checkout -q FETCH_HEAD && \
  node "$GUARD_DIR/dist/cli.js" . --format text
)
```

### Add as a reusable GitHub Action

```yaml
- uses: CraftCamp1/mcp-config-guard@bd05cdcf1683d248ff89bbcd27da69cb03f54003 # v1.1.2
  with:
    path: '.'
    fail-on: 'error'
    sarif-file: 'mcp-guard.sarif'
- if: always() && hashFiles('mcp-guard.sarif') != ''
  uses: github/codeql-action/upload-sarif@74c1aea9df7c0f02e9b7bfe4a8935abf2e5e3aa6 # v3
  with:
    sarif_file: 'mcp-guard.sarif'
```

### Direct repo/manual install

For Claude Code, clone the Agent Skill Exchange repository and copy this skill into `~/.claude/skills`:

```bash
git clone https://github.com/agentskillexchange/skills.git
mkdir -p ~/.claude/skills
cp -R skills/skills/mcp-config-guard ~/.claude/skills/mcp-config-guard
```

## Documentation

- https://github.com/CraftCamp1/mcp-config-guard
- https://github.com/CraftCamp1/mcp-config-guard/releases/tag/v1.1.2
