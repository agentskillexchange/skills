---
name: "Deploy apps and run pipelines with Buddy"
slug: "buddy-deploy-and-pipelines"
description: "Use the official Buddy.Works skill to deploy apps, expose local ports through tunnels, attach domains, and create, run and debug pipelines with the bdy CLI."
verification: "listed"
source: "https://github.com/buddy/buddy-plugin"
category: "CI/CD Integrations"
framework: "Claude Code"
tool_ecosystem:
  github_repo: "buddy/buddy-plugin"
---

# Deploy apps and run pipelines with Buddy

Use this skill when a developer wants the agent to ship code to Buddy.Works without opening the Buddy UI. The upstream `buddy` skill from [buddy/buddy-plugin](https://github.com/buddy/buddy-plugin) teaches the agent to drive Buddy through the `bdy` CLI. It can deploy a static site as an artifact with a public URL, or a server-side app to a sandbox with a public endpoint. It can also expose a locally running port through a tunnel, claim a free subdomain or buy a domain, put a distribution (CDN) in front of a site, and create and run pipelines. When a run fails, the agent reads its logs and proposes a fix. The agent maps plain-language requests, such as "deploy this app to production" or "check the last pipeline run and fix the failing tests", to `bdy` commands and checks flags with `bdy <command> --help`.

## Installation

Install the Buddy CLI, log in, and link the project directory to a Buddy project:

```sh
npm install -g bdy
bdy login
bdy proj link
```

Then install the [upstream Buddy skill](https://github.com/buddy/buddy-plugin/tree/main/skills/buddy):

```sh
npx skills@1.5.7 add buddy/buddy-plugin --skill buddy -a claude-code
```

In Claude Code you can install the full plugin instead. It bundles the same skill with slash commands:

```sh
claude plugin marketplace add buddy/buddy-plugin
claude plugin install buddy@buddy-plugin
```

## Slash commands in the plugin

- `/deploy [name] [path]` detects whether the app is a static site or a server-side app and deploys it.
- `/expose [port]` opens a tunnel to a local port and asks about authentication.
- `/status [name]` lists sandboxes, static sites, active tunnels, and pipeline run statuses.
- `/logs [name] [app-id]` shows logs of a deployed app or a pipeline run and suggests fixes.
- `/domain [target] [domain]` attaches a free subdomain, a new domain, or one already in the workspace.
- `/ci [pipeline]` runs a pipeline and follows the result, or generates and registers `buddy.yml` for a new one.

For direct API access, pair the skill with the [Buddy MCP server](https://buddy.works/docs/ai-agents/mcp) (`claude mcp add --transport http buddy https://mcp.buddy.works/mcp`). Setup details are in the [Buddy skills docs](https://buddy.works/docs/ai-agents/skills).
