---
name: "Magic Hour Media Generation"
slug: "magic-hour-media-generation"
description: "Generate and edit AI video, images, and audio through Magic Hour's remote MCP server or REST API, from selecting the right workflow and checking credit limits to polling asynchronous renders and reviewing final files."
category: "Image & Creative Automation"
framework: "MCP"
verification: "listed"
source: "https://github.com/magichourhq/skills"
---

# Magic Hour Media Generation

Use this skill when a user wants to create or edit AI video, images, or voice assets through [Magic Hour](https://magichour.ai/) using the official [Magic Hour MCP server](https://magichour.ai/mcp) or [REST API](https://docs.magichour.ai/). It covers choosing the right media route (image-to-video, text-to-video, AI image editing, lip sync, face swap, character replacement, or voice generation), verifying account access before spending credits, and delivering inspected local outputs.

## Prerequisites

- A Magic Hour account with available credits (free accounts include 300 signup credits plus up to 7 daily 100-credit claims; see [Magic Hour Pricing](https://magichour.ai/pricing) for current plan limits and commercial-use terms).
- An MCP-compatible client connected to the official Streamable HTTP server at `https://mcp.magichour.ai/` (supports OAuth 2.1 or a `MAGIC_HOUR_API_KEY` bearer token) or direct REST API access via the official Node.js, Python, Go, or Rust SDKs.

## Workflow

1. **Clarify the creative brief and budget.** Identify the target output format (aspect ratio, duration, audio or lip-sync needs) and source assets (portrait, product photo, reference clip, or script). Confirm the user's spending or credit limit before triggering billable renders.
2. **Verify connection before generating.** Check the active MCP connection or account status with a read-only call first. Never ask the user to paste API keys directly into chat; configure credentials via OAuth or environment variables (`MAGIC_HOUR_API_KEY`).
3. **Prepare still frames before animating.** For image-to-video or character workflows, inspect or refine the starting image with AI image editing first so identity, framing, and lighting hold up before spending video generation credits.
4. **Select the matching Magic Hour route.** Route the request to the closest capability in the [Magic Hour API Reference](https://docs.magichour.ai/api-reference) or upstream [magichourhq/skills](https://github.com/magichourhq/skills) collection (for example, `magic-hour-image-to-video`, `magic-hour-text-to-video`, `magic-hour-image-editing`, `magic-hour-talking-video`, or `magic-hour-face-swap`).
5. **Handle asynchronous renders without duplicate retries.** Video and audio jobs run asynchronously. Poll job status until completion and download the finished artifact rather than re-submitting a render if a response is slow. Failed video renders are automatically refunded in credits.
6. **Inspect output before delivery.** Verify dimensions, audio sync, visual continuity, and file readability before handing the final asset back to the user.

## Installation

### OpenClaw

```bash
clawhub install magic-hour-media-generation
```

### Direct repo/manual install

Clone the Agent Skill Exchange repository and copy this skill directory into the skill folder used by your agent runtime:

```bash
git clone https://github.com/agentskillexchange/skills.git
cp -R skills/skills/magic-hour-media-generation ~/.agent-skills/magic-hour-media-generation
```

### Optional Third-Party Installer

The `skills` npm package is maintained by Vercel Labs / third parties, not AgentSkillExchange. Pin the package version and pass the exact `name` from `SKILL.md` as one shell-quoted argument:

```bash
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --skill 'Magic Hour Media Generation'
```

## Upstream References

- Official skills repository: [magichourhq/skills](https://github.com/magichourhq/skills)
- Official MCP setup guide: [magichour.ai/mcp](https://magichour.ai/mcp)
- Official API documentation: [docs.magichour.ai](https://docs.magichour.ai/)
