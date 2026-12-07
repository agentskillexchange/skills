---
name: "MCP Config Guard"
slug: "mcp-config-guard"
description: "Audit MCP configuration files (.mcp.json, .cursor/mcp.json, .vscode/mcp.json, claude_desktop_config.json, mcp.yaml) and AI agent rules (AGENTS.md, .cursorrules) for hardcoded secrets, unpinned packages, insecure HTTP endpoints, and prompt-injection patterns using CraftCamp1/mcp-config-guard (16 rules, SARIF 2.1.0, GitHub Action)."
verification: "listed"
source: "https://github.com/CraftCamp1/mcp-config-guard"
category: "Security & Compliance"
framework: "Claude Code"
tool_ecosystem:
  github_repo: "craftcamp1/mcp-config-guard"
---

# MCP Config Guard

This skill runs read-only security and reliability audits on repository MCP configurations (`.mcp.json`, `.cursor/mcp.json`, `.vscode/mcp.json`, `claude_desktop_config.json`, `mcp.yaml`) and AI agent instruction files (`AGENTS.md`, `.cursorrules`) using the MIT-licensed, zero-dependency `CraftCamp1/mcp-config-guard` CLI and GitHub Action (`v1.1.2`).

It checks 16 rules (`MCP001`–`MCP016`) covering hardcoded secrets, unpinned `npx`/`uvx` commands, plain HTTP remote endpoints, missing timeouts, and prompt-injection markers. It supports JSON and SARIF 2.1.0 output for GitHub Code Scanning, inline PR annotations, and opt-in `--fix` remediation for safe rules.

Use this skill when auditing MCP setups before sharing a repo or adding PR security checks. Do not run `--fix` unless the user explicitly approves modifying config files.

## Installation

No source-backed install or usage instructions could be extracted automatically. Review the upstream project before running this skill in a sensitive workflow.

- Source: https://github.com/CraftCamp1/mcp-config-guard

## Documentation

- https://github.com/CraftCamp1/mcp-config-guard
- https://github.com/CraftCamp1/mcp-config-guard/releases/tag/v1.1.2
