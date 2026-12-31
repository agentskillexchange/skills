---
name: "ChronoVM Parallel MicroVM Swarms"
slug: "chronovm-swarm"
description: "Run isolated parallel Linux 6.12 KVM microVMs for browser, research, eval, workflow, and coding agent swarms via ChronoVM's remote MCP server or REST API, with ms live forks, 50 ms 3-way Merkle merges, and $0/hr idle sleep."
category: "Developer Tools"
framework: "Claude Code"
verification: listed
source: "https://github.com/apenugon/chronovm"
---

# ChronoVM Parallel MicroVM Swarms

Use this skill when an agent task needs isolated Linux execution, parallel candidate branching (running multiple hypotheses, builds, browser sessions, or evals concurrently), or safe untrusted code execution without touching the host machine.

## 1. Connect the MCP Server (Zero Install)

```bash
# Claude Code
claude mcp add --transport http chronovm https://chronovm.com/mcp

# Codex CLI
codex mcp add chronovm --url https://chronovm.com/mcp

# Stdio bridge (any MCP client)
npx -y chronovm-mcp
```

## 2. Provision an API Key (Zero Browser or Free $5 GitHub Starter)

- **Autonomous agents (no browser):** Call the zero-auth MCP tool `mint_agent_trial_key` or `POST https://chronovm.com/edge/v1/agent/trial` to receive an instant 24-hour `cvm_trk_*` API key with `$0.25` credit (~30+ live Linux 6.12 KVM microVM runs, 1 concurrent 2-vCPU / 2-GiB VM).
- **Humans (free $5 starter credit, no credit card):** Mint a key in 1 click at `https://chronovm.com/edge/auth/github/start` (`2` concurrent 4-vCPU / 8-GiB sandboxes).

## 3. Core Parallel Swarm Pattern

1. **Create & warm a base sandbox:** `POST https://chronovm.com/edge/v1/sandboxes` (or `pip install chronovm` / `npm install chronovm`).
2. **Checkpoint once:** Snapshot running RAM + `/workspace` disk state with Merkle CoW (`~7 ms`).
3. **Fork N workers in parallel:** Clone live state across branches (`~2–12 ms`) so each subagent tests a distinct hypothesis in isolation.
4. **3-way merge winning diffs:** Merge non-overlapping file edits in `/workspace` (`~50 ms`) without git merge conflicts.
5. **Freeze at $0/hr between turns:** Call `/sleep` while waiting for LLM reasoning or human approval; wake exact RAM state in milliseconds.

## Safety & Limits

- Every microVM runs inside a dedicated Linux 6.12 KVM guest with an egress SSRF firewall (private RFC1918 and cloud metadata IPs blocked by default).
- Always destroy temporary sandboxes (`DELETE /edge/v1/sandboxes/{vm_id}`) once artifacts are collected.
- Full docs & benchmarks: `https://chronovm.com/docs/mcp` and `https://chronovm.com/llms.txt`.
