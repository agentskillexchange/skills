---
name: "AION Forecast Audit"
slug: "aion-forecast-audit"
description: "Audit time-series forecast backtests when changing the history window may change which examples get scored. Compare matched errors, eligible coverage, and error by horizon across two runs."
verification: "listed"
source: "https://github.com/ztxtech/aion"
category: "Research & Scraping"
framework: "Multi-Framework"
---

# AION Forecast Audit

Audit forecast backtests when changing the history window may change which examples get scored. Freeze the eligible origins and target observations before inspecting errors. Verify that each run used only information available at its origin and did not move an origin to fill missing history. Do not score rows whose units, revisions or target definition differ without first resolving the conflict.

This skill is the stand-alone forecast audit from [AION](https://github.com/ztxtech/aion), a Node.js time-series research harness for experiments and evidence review. It is self-contained: its comparator is bundled at `scripts/forecast.mjs`, relative to this skill's directory, and uses only Node.js. Resolve that path from the skill directory rather than from the project working directory.

## Input contract

Call `compareForecastRuns(input)` with:

- `runs`: exactly two objects with distinct, non-empty `id` strings and a `rows` array.
- A row: `{ "key": key, "error": number | null, "weight": number }`. `error` is the absolute error; use `null` or omit it for a missing forecast. `weight` is optional, defaults to `1`, and must be a finite nonnegative number. A shared pair must use the same weight in both runs.
- A key: exactly `series`, `variable`, `origin`, `horizon` and `target`. All are non-empty strings except `horizon`, which must be a positive safe integer or a non-empty string. Use UTC timestamps.
- `eligible`: optional array of the exact keys in the planned schedule. Omit it to use the union of keys present in both runs. Duplicate keys are rejected.

The comparator returns `{ "ok": false, "issues": [...] }` for invalid input. On success, `runs` reports each run's valid, missing, nonfinite and off-schedule counts plus own-sample MAE; `coverage` partitions every eligible key exactly once as `shared`, `leftOnly`, `rightOnly` or `neither`, so the four always sum to `eligible`, and `shared` counts keys both runs carry even when the pair is not scorable (missing, nonfinite or zero-weight); `paired` contains the shared-case MAE pair and `difference` (`right - left`); and `byHorizon` splits the paired result by horizon. Own-sample and paired MAEs are weighted by `weight`; zero-weight rows are excluded from scoring and pairing. Rows outside `eligible` count as off schedule and are excluded from all scores and coverage. If no valid shared case exists, `paired` is `null`.

## Complete example

Write this script to `/tmp/forecast-audit.mjs`, replacing the directory in the command with the installed skill directory:

```js
import path from "node:path";
import { pathToFileURL } from "node:url";

const skillDirectory = process.env.FORECAST_AUDIT_SKILL_DIR;
if (!skillDirectory) throw new Error("Set FORECAST_AUDIT_SKILL_DIR to the installed skill directory");
const { compareForecastRuns } = await import(
  pathToFileURL(path.join(skillDirectory, "scripts/forecast.mjs"))
);

const key = (origin, target) => ({
  series: "load",
  variable: "mw",
  origin,
  horizon: 1,
  target,
});
const row = (origin, target, error) => ({
  key: key(origin, target),
  error,
});
const result = compareForecastRuns({
  runs: [
    { id: "24h", rows: [
      row("2026-01-02T00:00:00Z", "2026-01-02T01:00:00Z", 10),
      row("2026-01-05T00:00:00Z", "2026-01-05T01:00:00Z", 1),
      row("2026-01-06T00:00:00Z", "2026-01-06T01:00:00Z", 1),
    ] },
    { id: "96h", rows: [
      row("2026-01-02T00:00:00Z", "2026-01-02T01:00:00Z", null),
      row("2026-01-05T00:00:00Z", "2026-01-05T01:00:00Z", 2),
      row("2026-01-06T00:00:00Z", "2026-01-06T01:00:00Z", 2),
    ] },
  ],
});

if (!result.ok) throw new Error(result.issues.join("; "));
console.log(JSON.stringify(result, null, 2));
```

```sh
FORECAST_AUDIT_SKILL_DIR="/path/to/ztxtech-aion-forecast-audit" node /tmp/forecast-audit.mjs
```

The example reports own-sample MAE `4` for `24h` and `2` for `96h`, three eligible cases, all three present in both runs, and two of them scoreable. Its paired MAE is `[1, 2]`, so `difference` is `1`; 24h has the lower error on the cases both runs actually scored.

## Report the audit

Report invalid input separately from a substantive comparison. Include each run's own-sample MAE and its valid, missing, nonfinite and off-schedule counts, coverage of the eligible schedule, and the paired MAE and difference by horizon. Rank runs on shared cases only. When `paired` is `null`, report that no comparison exists.

Paired results describe only shared cases. Deployment requires the full eligible schedule and the actual fallback or failure cost; when that policy is unknown, leave deployment performance open.

## Installation

Install the forecast audit skill from the upstream AION repository with the `skills` CLI:

```bash
npx skills add ztxtech/aion --skill ztxtech-aion-forecast-audit
```

Or install the copy published in the Agent Skill Exchange catalog:

```bash
git clone --depth 1 https://github.com/agentskillexchange/skills.git /tmp/ase-aion-forecast-audit
mkdir -p ~/.agent-skills
cp -R /tmp/ase-aion-forecast-audit/skills/aion-forecast-audit ~/.agent-skills/
```

To initialize the full AION research harness in a project, run:

```bash
npx @ztxtech/aion init
```
