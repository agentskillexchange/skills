---
name: "MimikFlow Hot Leads Daily Rundown"
slug: "mimikflow-hot-leads-daily-rundown"
description: "Official MimikFlow skill for a read-only morning sales brief. Through the MimikFlow MCP server the agent lists the hot leads and why they are hot (dated buying signals, post engagers, profile visitors), who to call first, the AI drafts waiting for approval, the conversations that need a human answer, and today's meetings. Nothing is sent or spent."
verification: "listed"
source: "https://github.com/mohamedalani/mimikflow-mcp/tree/main/skills/hot-leads-daily-rundown"
category: "Integrations & Connectors"
framework: "Claude Code"
---

# MimikFlow Hot Leads Daily Rundown

This skill turns a MimikFlow account into a short morning brief for a founder or salesperson. MimikFlow is a hosted AI SDR: it finds hot leads (dated buying signals such as fundraising, hiring or a new role, people who reacted to the user's posts or a competitor's posts, profile visitors), works them across LinkedIn, email and WhatsApp, finds phone numbers so the user can call the hottest ones, and books meetings. The agent reads that state through the hosted MimikFlow MCP server at `https://mimikflow.com/api/mcp` (Streamable HTTP, OAuth 2.1 sign-in, no API key).

The brief covers who is hot right now and the signal behind it with its date, who to call first with the number already found, which AI-written drafts wait for approval, which conversations were handed to a human, and the meetings booked for today. The skill only reads: it never approves a draft, sends a message or spends a credit, and it quotes names, signals and dates exactly as the tools return them instead of inventing reasons. When the MimikFlow tools are not connected, it tells the user how to connect the server and stops.

Use it when someone asks for their daily sales rundown, their hot leads, who to call today, or what is waiting for them in MimikFlow. It needs a MimikFlow account (paid plans, 14-day free trial). A companion skill in the same repository, `multichannel-follow-up`, handles the approval inbox and replies with explicit confirmation before anything is sent.

## Installation

### Upstream (official MimikFlow skills)

This command installs both official MimikFlow skills, this one and `multichannel-follow-up`:

```bash
npm exec --package=skills@1.5.7 -- skills add mohamedalani/mimikflow-mcp
```

In Claude Code, the plugin installs the same 2 skills and the MimikFlow MCP server together:

```text
/plugin marketplace add mohamedalani/mimikflow-mcp
/plugin install mimikflow@mimikflow
```

### Direct repo/manual install

For Claude Code, clone the Agent Skill Exchange repository and copy this skill into `~/.claude/skills`, where Claude Code finds personal skills:

```bash
git clone https://github.com/agentskillexchange/skills.git
mkdir -p ~/.claude/skills
cp -R skills/skills/mimikflow-hot-leads-daily-rundown ~/.claude/skills/mimikflow-hot-leads-daily-rundown
```

This copy adds the skill's instructions only. For live MimikFlow data, connect the MimikFlow MCP server at `https://mimikflow.com/api/mcp` separately (for example `claude mcp add --transport http mimikflow https://mimikflow.com/api/mcp`), or use the plugin above, which sets up both.

## Documentation

- https://github.com/mohamedalani/mimikflow-mcp
- https://mimikflow.com/features/mcp
- https://mimikflow.com/privacy
