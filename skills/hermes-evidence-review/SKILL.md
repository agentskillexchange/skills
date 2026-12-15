---
name: "Hermes Labs Evidence Review"
slug: "hermes-evidence-review"
description: "Check whether missing evaluation cases could change a release decision. Use the planned case roster and scored totals to calculate evaluation coverage and the possible pass rate across all planned cases."
category: "Code Quality & Review"
framework: "Multi-Framework"
verification: "listed"
source: "https://hermes-labs.ai/agentic/hermes-evidence-review/SKILL.md"
---

# Hermes Labs Evidence Review

Use this skill when a benchmark or release evaluation reports a pass rate for fewer cases than the plan called for. Get the planned count from the case roster and the scored count from the evaluation report. Check that the totals cover the same run and count each planned case once. Use pass counts only for equally weighted cases with a binary outcome.

## Installation

Install for Codex with the optional skills CLI, or replace `codex` with `claude-code` for Claude Code.

```sh
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --skill "Hermes Labs Evidence Review" -a codex
```

For clients that support Streamable HTTP MCP, register `https://hermes-labs.ai/api/mcp` and list its tools. The read-only server accepts aggregate counts and evidence flags. Keep case records, traces and logs in the evaluation system. The [browser calculator](https://hermes-labs.ai/services#evidence-review-mcp) reproduces the bounds without a model account or API key. Set its pass target to 85% to compare the same threshold.

## Check a release threshold

Call `assess_evidence_coverage` with the following example inputs.

```json
{
  "expected_cases": 100,
  "observed_cases": 80,
  "observed_passes": 72,
  "independent_source_available": true,
  "failures_inspected": false
}
```

Report 80% coverage, 20 missing cases and a possible full-set pass rate of 72% to 92%. An 85% release threshold remains unresolved because the range spans it. Ask for the missing outcomes before drawing a release conclusion. Set each evidence flag according to the evidence available and omit `observed_passes` when eligible pass counts are unknown. In that case, report coverage and missing cases.

These bounds describe the possible outcomes of the unscored cases. They are not statistical confidence intervals, and the tool does not verify the supplied counts or evidence flags.

Without MCP, calculate the same quantities locally. Require integer counts with `expected_cases > 0` and `0 <= observed_passes <= observed_cases <= expected_cases`. Coverage is `observed_cases / expected_cases`; missing cases are `expected_cases - observed_cases`. The minimum full-set pass rate is `observed_passes / expected_cases`, and the maximum is `(observed_passes + missing_cases) / expected_cases`. Multiply rates by 100 to express percentages. When eligible pass counts are unknown, calculate only coverage and missing cases.
