---
name: "SCOUT Buyers"
slug: "scout-buyers"
description: "Stress-tests pricing pages, landing copy, feature specs, and pre-deploy UI diffs against skeptical North American buyer panels via zero-key remote MCP or HTTPS API, returning readiness scores, dealbreakers, and A/B winners."
category: "Marketing & Growth"
framework: "Multi-Framework"
verification: listed
source: "https://github.com/anzy-renlab-ai/scout-mcp"
---

# SCOUT Buyers

Use this skill when a user asks whether a pricing page, landing page, headline variant, or pre-deploy UI `git diff` will convert with North American buyers. Standard LLM self-review tends to be overly polite; this skill calls SCOUT's external adversarial buyer-panel engine via remote Streamable HTTP MCP (`https://scout.renlab.ai/mcp`, zero API key needed for sandbox runs) or direct HTTPS REST (`https://scout.renlab.ai/api/v1/*`).

## When to Use

- Roast a live SaaS pricing page, landing URL, or draft hero copy with skeptical US buyer personas (`scout_roast_buyers`).
- Run a forced-choice A vs B showdown between two pricing structures, headlines, or competitor URLs (`scout_ab_showdown`).
- Audit a pre-deploy UI/pricing `git diff` before merging a PR, returning `SHIP_IT` / `ITERATE` / `BLOCK_MERGE` plus PR-comment Markdown (`scout_audit_diff`).
- Interrogate skeptical buyer personas with follow-up questions to verify whether a pricing or offer fix flips a `PASS` into a `BUY` (`scout_interrogate_buyers`).

Do not submit private credentials, internal configuration files, customer PII, or unreleased confidential backend source code.

## Setup

Zero-key sandbox (works immediately in Claude Code, Cursor, or Codex):

```bash
claude mcp add --transport http scout https://scout.renlab.ai/mcp
```

Optional free API key for 5-buyer full panels and 15–300 buyer studies: `https://scout.renlab.ai/agents`

## Instructions

1. Confirm the public URL, draft copy, or public-facing UI diff excerpt to test.
2. Invoke `scout_roast_buyers`, `scout_ab_showdown`, or `scout_audit_diff` via the attached `scout` MCP server (or POST JSON to `https://scout.renlab.ai/api/v1/roast`, `/ab`, or `/audit-diff`).
3. Present the Readiness Score (0–100), buyer split (`BUY` / `UNSURE` / `PASS`), top dealbreakers, concrete Before→After rewrites, and shareable report link (`/p/<slug>`) in chat without modifying local files automatically.
4. Treat synthetic buyer results as fast pre-flight linting to catch positioning and pricing blind spots before live customer interviews or A/B tests.
