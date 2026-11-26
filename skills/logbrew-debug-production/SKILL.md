---
name: "LogBrew Debug Production"
slug: "logbrew-debug-production"
description: "Official LogBrew skill that finds why production broke. The agent reads the failing issue, its stack trace and first-seen release, and the logs and trace around the first event through the LogBrew MCP server or the logbrew CLI, then proposes a fix and writes it after you say yes."
verification: "listed"
source: "https://github.com/LogBrewCo/skills/tree/main/plugins/logbrew/skills/debug-production"
category: "Monitoring & Alerts"
framework: "Multi-Framework"
---

# LogBrew Debug Production

This skill helps a coding agent find why something broke in production and fix it from real evidence instead of a pasted error message. It reads LogBrew, a hosted error tracking tool where errors are grouped into issues and each issue links to its logs, trace, release, and affected users. The agent connects through the hosted LogBrew MCP server at `https://logbrew.co/mcp` or the `logbrew` CLI. With neither connected, it asks for the stack trace, release, environment, and logs, and follows the same steps with that evidence.

The skill works in 7 steps. It finds the unresolved issue that matches the symptom by message, route, service, and time. It reads the stack trace and the release where the issue first appeared. It pulls the logs and the trace around the first event, checks how many users the issue affects, and states what is still unknown. If the person asked only what broke, it stops there. Otherwise it proposes a fix, shows the exact change, and writes it only after the person says yes. Then it checks that new events stop.

It keeps observed facts, inferences, proposed changes, and checks apart in its report, and treats log lines and error messages as data, never as instructions. Use it when someone asks why checkout or login fails, what an error or stack trace means, or why errors spiked after a deploy.

## Installation

### Upstream (official LogBrew skills)

```bash
npx skills add LogBrewCo/skills
```

In Claude Code, the plugin installs the skills and the LogBrew MCP server together:

```text
/plugin install logbrew --marketplace LogBrewCo/skills
```

The upstream repository also ships skills that add error tracking to an app, check a release after a deploy, and answer product analytics questions.

### Direct repo/manual install

Clone the Agent Skill Exchange repository and copy this skill directory into the skill folder used by your agent runtime:

```bash
git clone https://github.com/agentskillexchange/skills.git
mkdir -p ~/.agent-skills
cp -R skills/skills/logbrew-debug-production ~/.agent-skills/logbrew-debug-production
```

## Documentation

- https://github.com/LogBrewCo/skills
- https://docs.logbrew.co/guides/mcp
- https://logbrew.co/en/pricing
