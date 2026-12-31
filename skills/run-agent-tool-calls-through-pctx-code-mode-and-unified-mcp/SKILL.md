---
name: "Run agent tool calls through pctx Code Mode and unified MCP"
slug: "run-agent-tool-calls-through-pctx-code-mode-and-unified-mcp"
description: "Put pctx between agents and tools so MCP servers and custom tools can run through a code-oriented execution layer instead of one-off tool calls."
github_stars: 264
verification: "security_reviewed"
source: "https://github.com/portofcontext/pctx"
author: "Port of Context"
publisher_type: "organization"
category: "Developer Tools"
framework: "MCP"
tool_ecosystem:
  github_repo: "portofcontext/pctx"
  github_stars: 264
  npm_package: "@portofcontext/pctx"
  npm_weekly_downloads: 285
---

# Run agent tool calls through pctx Code Mode and unified MCP

Put pctx between agents and tools so MCP servers and custom tools can run through a code-oriented execution layer instead of one-off tool calls.

## Prerequisites

pctx CLI, Python SDK or npm package, MCP-compatible client or OpenAI Agents SDK

## Installation

Install or set up from the source-backed instructions:

Install the pctx CLI with Homebrew (`brew install portofcontext/tap/pctx`) or npm (`npm i -g @portofcontext/pctx`). For SDK sessions, run `pctx code-mode serve`; Python clients can use `pip install pctx-client`. For a unified MCP server, run `pctx code-mode init`, register only approved servers with `pctx code-mode add` using each server's name and URL, then check `pctx code-mode list`. Review exposed tools and permissions before running `pctx code-mode dev` or `pctx code-mode start --stdio`.

- Source: https://github.com/portofcontext/pctx

## Documentation

- https://github.com/portofcontext/pctx

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/run-agent-tool-calls-through-pctx-code-mode-and-unified-mcp/)
