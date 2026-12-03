---
name: "LogBrew Debug Production"
slug: "logbrew-debug-production"
description: "Official LogBrew skill that finds why production broke. The agent reads the failing issue, its stack trace and first-seen release, and the logs and trace around the first event through the LogBrew MCP server or the logbrew CLI, then proposes the smallest fix and checks that the error stops after the deploy."
verification: "listed"
source: "https://github.com/LogBrewCo/skills/tree/main/plugins/logbrew/skills/debug-production"
category: "Monitoring & Alerts"
framework: "Claude Code"
---

# LogBrew Debug Production

This skill helps a coding agent find why something broke in production and fix it from real evidence instead of a pasted error message. It reads LogBrew, a hosted error tracking tool that groups errors into issues and links each issue to its logs, trace, release, and affected users. The agent connects through the hosted LogBrew MCP server at `https://logbrew.co/mcp` or the `logbrew` CLI. With neither connected, it asks for the stack trace, release, environment, and logs, and works from that evidence.

The agent picks the unresolved issue that matches the symptom by message, route, service, and time. It reads the stack trace and the release where the issue first appeared, then the logs and the trace around the first event, and checks how many users the issue affects. Its report keeps what it observed, what it inferred, and what is still unknown apart. From there it proposes the smallest fix with a test that fails the same way. After the deploy, it checks whether the error comes back.

Use it when someone asks why checkout or login fails, what an error or stack trace means, or why errors spiked after a deploy. It works in Claude Code and in other agents that load `SKILL.md` skills, such as Cursor and Codex.

## Installation

### Upstream (official LogBrew skills)

This command installs all 4 official LogBrew skills: this one, plus skills that add error tracking to an app, check a release after a deploy, and answer product analytics questions.

```bash
npm exec --package=skills@1.5.7 -- skills add LogBrewCo/skills
```

In Claude Code, the plugin installs the same 4 skills and the LogBrew MCP server together:

```text
/plugin marketplace add LogBrewCo/skills
/plugin install logbrew@logbrew
```

### Direct repo/manual install

For Claude Code, clone the Agent Skill Exchange repository and copy this skill into `~/.claude/skills`, where Claude Code finds personal skills:

```bash
git clone https://github.com/agentskillexchange/skills.git
mkdir -p ~/.claude/skills
cp -R skills/skills/logbrew-debug-production ~/.claude/skills/logbrew-debug-production
```

This copy adds the skill's instructions only. For live LogBrew data, connect the LogBrew MCP server at `https://logbrew.co/mcp` separately, or use the plugin above, which sets up both.

## Documentation

- https://github.com/LogBrewCo/skills
- https://docs.logbrew.co/guides/mcp
- https://logbrew.co/en/pricing
