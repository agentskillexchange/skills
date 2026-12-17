---
name: "SeedTopic Reddit Pre-Check & MCP"
slug: "seedtopic-reddit-precheck"
description: "Run zero-credit subreddit rule and 3-tier deletion-risk pre-checks, inspect logged-out visibility, and submit compliant Reddit posts, comments, and OP replies via the zero-dependency Python 3.10+ SeedTopic MCP server (v0.2.0) with offline --demo mode."
verification: "listed"
source: "https://github.com/Pocketaigc/seedtopic-mcp"
category: "Developer Tools"
framework: "Claude Code"
tool_ecosystem:
  github_repo: "Pocketaigc/seedtopic-mcp"
---

# SeedTopic Reddit Pre-Check & MCP

Use this skill when preparing technical launches, Show HN follow-ups, or community discussions for Reddit and you want an AI agent to check subreddit rules, flair requirements, and deletion-risk signals before drafting or submitting.

## Capabilities

- **Offline zero-key `--demo` mode (`v0.2.0`)**: Run all 5 read-only MCP tools locally with zero API key and zero network calls (`--demo --self-check`), including 10 built-in 14-day subreddit survival baselines. Write tools safely fail closed with `DEMO_MODE_READ_ONLY`.
- **Subreddit rule & deletion-risk pre-checks (0 credits)**: Query target subreddit rules, flair metadata, and 3-tier L1 risk advisories via `seedtopic_preview_order` or the free web pre-checker at [SeedTopic Subreddit Pre-Check](https://seedtopic.com/tools/subreddit-precheck?lang=en).
- **7 MCP tools (5 read-only + 2 write)**: `seedtopic_get_account`, `seedtopic_list_catalog`, `seedtopic_list_orders`, `seedtopic_get_order`, `seedtopic_preview_order`, `seedtopic_create_order`, and `seedtopic_cancel_order`.
- **Idempotent publishing & logged-out visibility checks**: Live publishing uses `Idempotency-Key` and preview version locks via the SeedTopic Customer REST API (`/api/client/v1`), with 48h/7d/14d/30d logged-out retention tracking.

## Installation

### Local offline demo via uvx (pinned to v0.2.0 commit SHA)

```bash
uvx --from git+https://github.com/Pocketaigc/seedtopic-mcp@a87f3dbbe98498595c4ebd1f0215c0f6bf646ee5 seedtopic-mcp --demo --self-check
```

### Direct repo/manual install

Clone the Agent Skill Exchange repository and copy this skill directory into the skill folder used by your agent runtime:

```bash
git clone https://github.com/agentskillexchange/skills.git
cp -R skills/skills/seedtopic-reddit-precheck ~/.agent-skills/seedtopic-reddit-precheck
```

## Workflow

1. **Discover compliant products**: Call `seedtopic_list_catalog` (`service_type="post"` or `"comment"`) to retrieve valid `product_id` values and retention tiers.
2. **Pre-check draft and subreddit rules (0 credits)**: Call `seedtopic_preview_order` with `product_id` and `items` (`[{"target": "SideProject", "title": "...", "body": "..."}]`) to inspect subreddit rule compliance, deletion-risk tier, exact credit quote, and version locks.
3. **Inspect live status**: After any authorized live order (requiring `SEEDTOPIC_API_KEY` and without `--demo`), call `seedtopic_get_order` to inspect logged-out public visibility and retention status.

## Source & Documentation

- [SeedTopic MCP Server (`v0.2.0` MIT)](https://github.com/Pocketaigc/seedtopic-mcp)
- [SeedTopic MCP & REST API Documentation](https://seedtopic.com/api-docs?lang=en#mcp)
- [SeedTopic Free Subreddit Rule Pre-Check](https://seedtopic.com/tools/subreddit-precheck?lang=en)
- [SeedTopic Official Homepage](https://seedtopic.com/en/home)
