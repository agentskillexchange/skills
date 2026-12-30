---
name: "SlopBuster"
slug: "slopbuster"
description: "Scores a repository for AI-written slop with 24 built-in rules and 15 adapter presets, records the score in a baseline that a later change may not lower, and reports which of twelve quality capabilities an agent has proven with a check command. Ships an MCP server with slop_check, slop_score, slop_pipeline and slop_assurance, and runbooks that walk an agent through mutation testing, property tests, statecharts, API contracts, chaos runs and TLA+ models."
category: "Code Quality & Review"
framework: "Claude Code"
verification: listed
source: "https://github.com/warsang/SlopBuster"
---

# SlopBuster

SlopBuster is a command line tool and MCP server that scores a repository from 0 to 100 for the failure modes AI-written code leaves behind, then keeps that number honest. It reads 24 built-in rule families: placeholder comments such as `// ... existing code ...`, comments that narrate a diff, inline suppressions (`eslint-disable`, `@ts-ignore`, `# noqa`), tests with no assertion, `.only` and `.skip`, empty catch blocks, swallowed promises, copied blocks, oversized files and functions, editor artifacts, and literal credentials. Alongside the rules it runs adapter presets for the tools a project already has, including ESLint, Biome, `tsc`, `node --test`, Ruff, mypy, `go vet`, clippy, ShellCheck, Semgrep, gitleaks, actionlint, desloppify and Specular's findings file, and it accepts any command that prints `file:line: message` or exits non-zero.

Every finding lands in `slopbuster.baseline.json` as a counted entry or as an exemption with a written reason, so a run fails when a new finding appears or when the recorded score drops. The tool ships no suppression syntax of its own, because a comment cannot be reviewed.

Above the score sits the part that linters cannot reach: twelve pipeline capabilities, each with an artifact and an argv check command. A capability is proven only when the artifact exists and the command exits zero, which turns mutation testing, property tests, state machines, API contracts, deterministic simulation, chaos runs and TLA+ models into work an agent can perform and verify rather than promise.

## Installation

### Claude Code

```bash
npm install --save-dev slopbuster
npx slopbuster init
```

`init` writes `slopbuster.config.json`, a CI workflow, `AGENTS.md` and the agent snippet. Copy the skill directory into `.claude/skills/slopbuster/` so the runtime picks up the rules of engagement described below.

### Cursor

```bash
npm install --save-dev slopbuster
npx slopbuster init
```

Place the skill at `.cursor/skills/slopbuster/`.

### Codex

```bash
npm install --save-dev slopbuster
npx slopbuster init
```

Place the skill at `.agents/skills/slopbuster/`.

### Direct repo/manual install

Clone the Agent Skill Exchange repository and copy this skill directory into the skill folder used by your agent runtime.

```bash
git clone https://github.com/agentskillexchange/skills.git
cp -R skills/skills/slopbuster ~/.agent-skills/slopbuster
```

The tool itself installs from npm, and it also runs from a checkout with no build step.

```bash
npm install --save-dev slopbuster
npx slopbuster check
```

### Optional Third-Party Installer

The `skills` npm package is maintained by Vercel Labs / third parties, not by AgentSkillExchange. If you choose to use it, pin the package version.

```bash
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --skill 'SlopBuster'
```

## The commands an agent runs

| Command | What it answers |
|---|---|
| `slopbuster check` | the full run: verdict, score, findings grouped by rule with the fix for each |
| `slopbuster check --no-adapters` | the built-in rules only, which needs no external tool |
| `slopbuster pipeline` | the twelve capabilities, each with its state and its check command |
| `slopbuster assurance` | the six deep risk lanes: evidence, waiver, debt or missing |
| `slopbuster doctor` | which tools are installed, which are a config file with no binary behind it |
| `slopbuster rules` | every rule id with its class, weight and default severity |

The exit code is 0 for a pass, 1 for a failed check or a regression against the baseline, 2 for bad usage or bad config, and 3 when the tool could not run at all.

## Declaring a capability

A capability is declared in `slopbuster.config.json` with the artifacts it produces and a command that fails without them.

```json
{
  "pipeline": {
    "required": ["tooling", "contract"],
    "tooling": {
      "evidence": ["eslint.config.mjs", "tsconfig.json"],
      "check": ["node", "scripts/check-tooling.mjs"]
    },
    "contract": {
      "evidence": ["contract/openapi.yaml"],
      "check": ["node", "scripts/check-contract.mjs"]
    },
    "mutation": {
      "debt": "Stryker is not installed yet, and the suite has never been measured against injected faults."
    }
  }
}
```

The states are `missing`, `scaffolded`, `proven`, `broken`, `waived` and `debt`. A required capability that is missing, scaffolded, broken or carried as debt fails the run, so an agent that writes a plan instead of a check leaves visible evidence of the gap. A waiver is a claim about the code, and debt is a note about work not yet done.

## Rules of engagement for the agent

1. Fix the finding, never suppress it. The suppression rules convert `eslint-disable`, `@ts-ignore`, `# noqa` and `.skip` straight back into findings, so a suppression makes the run redder.
2. Never edit `slopbuster.baseline.json` to make a run green. Re-baselining is a maintainer decision recorded in a commit that accepts the debt, with the reason in the message.
3. Never delete or rename a failing test. Two rules exist because that works.
4. Report what could not be run. Every report ends with a **Not checked** list, and an unverified claim is worse than a known gap.
5. When a finding is wrong, say where and why. A false positive is a rule bug, and it gets fixed in the rule.

## The MCP server

`slopbuster-mcp` speaks JSON-RPC over stdio, uses the same engine as the CLI, and ships no dependencies of its own.

| Tool | What it returns |
|---|---|
| `slop_pipeline` | which of the twelve capabilities are proven, scaffolded, missing or carried as debt |
| `slop_check` | the full run with findings grouped by rule and the fix for each |
| `slop_score` | one line with the score and the verdict, built-in rules only |
| `slop_rules` | every rule with its class, weight and severity |
| `slop_explain` | what one rule detects, why it exists, and how to fix it |
| `slop_assurance` | the six risk lanes and which of them are answered |

```bash
npx -y slopbuster slopbuster-mcp
```

## When not to use it

SlopBuster measures shapes and declared evidence; it cannot tell whether the shape is the right one, and it cannot judge whether a contract schema describes a sensible API. A repository with no tests and no CI gets a score that mostly reflects that absence, so start with `slopbuster init` and one required capability before trusting the number.

## Links

- Source and documentation: https://github.com/warsang/SlopBuster
- Package: https://www.npmjs.com/package/slopbuster
- Project site: https://cyber.merovea.tech
- License: MIT
