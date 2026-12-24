---
name: "Health Vietnam Lab Result Interpreter"
slug: "health-vietnam-lab-interpreter"
description: "Interpret routine blood-test and lab results (HbA1c, lipid panel, CKD-EPI 2021 eGFR, FIB-4 liver fibrosis, HOMA-IR/TyG, thyroid TSH/FT4, and SI mmol/L vs mg/dL unit conversion) using Health Vietnam's zero-auth Remote MCP endpoint at https://healthvietnam.com/mcp and canonical 8-language medical guides."
github_stars: 7
verification: "listed"
source: "https://github.com/healthvietnam/healthvietnam.com"
author: "HealthVietnam.com"
category: "Research & Scraping"
framework: "Claude Code"
tool_ecosystem:
  github_repo: "healthvietnam/healthvietnam.com"
  github_stars: 7
---

# Health Vietnam Lab Result Interpreter

Use this skill when a user shares routine blood-test values (glucose, HbA1c, cholesterol/LDL/HDL/triglycerides, creatinine, AST/ALT/platelets, thyroid TSH/FT4, fasting insulin, or CBC values) and needs plain-language educational interpretation, SI-to-conventional unit conversion, or clinical score calculations.

## Zero-Auth Remote MCP Connection

Connect directly to the public read-only Streamable HTTP MCP server (`https://healthvietnam.com/mcp`, 12 read-only tools covering 60 clinical calculators and 52 health quiz methodologies) with no API key or signup required:

```bash
claude mcp add --transport http health-vietnam https://healthvietnam.com/mcp
```

Or install all 5 Health Vietnam skills from the upstream repository:

```bash
npx skills add healthvietnam/healthvietnam.com
```

## Supported Clinical Tools (`calculate_health_metric`)

| Lab Question | MCP Tool (`tool`) | Clinical Standard | Interactive Web Calculator |
| :--- | :--- | :--- | :--- |
| **HbA1c <-> Average Glucose (eAG)** | `hba1c` | ADAG equation (`%`, `mmol/mol`, `mg/dL`, `mmol/L`) | `https://healthvietnam.com/en/tools/hba1c` |
| **Cholesterol & Lipid Panel** | `lipid` | Non-HDL, TC/HDL ratio & Sampson-NIH 2020 / Friedewald LDL (`mmol/L` & `mg/dL`) | `https://healthvietnam.com/en/tools/lipid` |
| **Kidney Function (eGFR)** | `egfr` | Race-free CKD-EPI 2021 + KDIGO stages G1-G5 | `https://healthvietnam.com/en/tools/egfr` |
| **Liver Fibrosis Risk (FIB-4)** | `fib4` | FIB-4 & AST/ALT ratio | `https://healthvietnam.com/en/tools/fib4` |
| **Insulin Resistance (HOMA-IR / TyG)** | `homa-ir` | Fasting insulin + glucose / triglycerides + glucose | `https://healthvietnam.com/en/tools/homa-ir` |

All 60 clinical tools and public methodology dossiers are documented at `https://healthvietnam.com/en/tools/methodology`.

## Workflow

1. **Confirm exact lab units first:** Check whether values are reported in SI units (`mmol/L`, `umol/L`) or US units (`mg/dL`). Call `get_clinical_methodology` for the target `tool` slug to verify required input fields and valid units.
2. **Compute via `calculate_health_metric`:** Pass `tool`, validated `inputs`, and `lang` (`vi`, `en`, `zh`, `th`, `id`, `lo`, `km`, `my`) rather than doing mental arithmetic. Use synthetic or non-identifying values; remote MCP queries are sent to `healthvietnam.com/mcp`.
3. **Add educational context:** Call `search_medical_guides` for relevant condition and nutrition guides and cite the returned canonical HTML URLs on `https://healthvietnam.com`.
4. **Enforce safety boundaries:** Provide informational, non-diagnostic explanations, prioritize reference ranges printed on the user's own lab report, and note clinical exceptions (for example, Friedewald LDL invalidity when triglycerides >= 400 mg/dL).

## Attribution and license

Adapted from [Health Vietnam’s Clinical Lab Result Interpreter](https://github.com/healthvietnam/healthvietnam.com/blob/main/skills/lab-result-interpreter/SKILL.md), © 2026 [Health Vietnam](https://healthvietnam.com), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Changes: added ASE catalog metadata and connection instructions; condensed the upstream tool table, workflow, and clinical caveats. This adapted content retains its CC BY 4.0 license.

## Installation

Install or set up from the source-backed instructions:

npx skills add healthvietnam/healthvietnam.com

- Source: https://github.com/healthvietnam/healthvietnam.com

