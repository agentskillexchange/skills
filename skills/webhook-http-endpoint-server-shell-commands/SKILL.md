---
name: "Webhook Lightweight HTTP Endpoint Server for Shell Command Execution"
slug: "webhook-http-endpoint-server-shell-commands"
description: "Webhook is a lightweight, configurable tool written in Go that creates HTTP endpoints on your server to execute shell commands. It supports JSON and YAML hook definitions with rule-based triggering, request payload parsing, and data passthrough to scripts via command-line arguments or environment variables."
github_stars: 11718
verification: "security_reviewed"
source: "https://github.com/adnanh/webhook"
author: "Adnan Hajdarević"
category: "Integrations & Connectors"
framework: "Custom Agents"
tool_ecosystem:
  github_repo: "adnanh/webhook"
  github_stars: 11718
---

# Webhook Lightweight HTTP Endpoint Server for Shell Command Execution

Webhook is a lightweight, configurable tool written in Go that creates HTTP endpoints on your server to execute shell commands. It supports JSON and YAML hook definitions with rule-based triggering, request payload parsing, and data passthrough to scripts via command-line arguments or environment variables.

## Installation

Download a matching binary from the [official releases](https://github.com/adnanh/webhook/releases), inspect the release and any provided checksum, and extract it into an isolated evaluation directory. Use an unprivileged Linux account; do not register a system service.

Create `hooks.json` with a harmless, fixed command and no request-derived arguments:

```json
[{"id":"ase-smoke","execute-command":"/usr/bin/printf","pass-arguments-to-command":[{"source":"string","name":"ase-smoke-ok"}],"include-command-output-in-response":true,"http-methods":["POST"]}]
```

Confirm `/usr/bin/printf` exists, then start the extracted binary on loopback only:

```bash
./webhook -hooks hooks.json -ip 127.0.0.1 -port 9000
```

From a second terminal:

```bash
curl --fail -X POST http://127.0.0.1:9000/hooks/ase-smoke
```

Expect `ase-smoke-ok`, then stop the server. This unauthenticated fixture is local-only. Before accepting external requests, require signature validation, restricted methods and approved fixed commands; never pass untrusted payloads into a shell. Review the [hook definition](https://github.com/adnanh/webhook/blob/master/docs/Hook-Definition.md) and upstream rules before enabling writes or deployments.

- Source: https://github.com/adnanh/webhook

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/webhook-http-endpoint-server-shell-commands/)
