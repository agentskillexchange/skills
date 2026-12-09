---
name: "LintLang Agent Configuration Audit"
slug: "lintlang-agent-config-audit"
description: "Use LintLang's deterministic CLI to inspect a named AI-agent instruction file, tool definition, or supported Python prompt pipeline for ambiguous tool descriptions, missing operational bounds, schema-description mismatches, mixed output contracts, and other covered structural defects. Choose this when reviewing or changing agent-facing configuration or adding a static CI check. Scans run locally without a model call or network request; findings are advisory and do not establish runtime safety."
verification: "listed"
source: "https://github.com/hermes-labs-ai/lintlang"
category: "Code Quality & Review"
framework: "Multi-Framework"
tool_ecosystem:
  github_repo: "hermes-labs-ai/lintlang"
---

# LintLang Agent Configuration Audit

Use LintLang when the task is to inspect how an AI agent is instructed or which
structured tools it can choose. It scans named Markdown instruction files such
as `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, and `SKILL.md`, plus supported YAML,
JSON, text, and Python prompt patterns. It reports bounded findings such as
missing descriptions, overlapping tool choices, absent stop conditions, and
schema-language mismatches. It is not a general-purpose prose or Python linter.

## Install the skill

For Codex:

```bash
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --skill "LintLang Agent Configuration Audit" -a codex
```

For Claude Code:

```bash
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --skill "LintLang Agent Configuration Audit" -a claude-code
```

## Run an audit

Ask which exact file to inspect if the user did not name one; do not scan a
whole repository by assumption. Use an installed `lintlang` CLI when available,
or run a pinned release without a persistent install:

```bash
uvx --from lintlang==0.9.0 lintlang scan --format json -- ./AGENTS.md
```

For a CI job that should fail on MEDIUM or higher findings, add an explicit
exit policy:

```bash
uvx --from lintlang==0.9.0 lintlang scan --format json --fail-on review -- ./AGENTS.md
```

Use `--fail-on fail` instead to fail only on HIGH or CRITICAL findings.
Without a `--fail-on` policy, findings alone do not make the advisory command
exit nonzero; inspect its JSON even when the exit status is zero.

Read the JSON `verdict`, `input_error`, and `skipped` fields. Report locations
and finding codes with their specific fixes. `SKIPPED` means no covered content
was inspected; `ERROR` means the scan did not run. `PASS` means only that this
version found no covered findings above LOW in the selected input. LintLang
makes no model call during a scan and does not rewrite the file, select tools,
or prove that an agent is safe at runtime.

## Installation

No source-backed install or usage instructions could be extracted automatically. Review the upstream project before running this skill in a sensitive workflow.

- Source: https://github.com/hermes-labs-ai/lintlang
