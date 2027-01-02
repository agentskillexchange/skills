---
name: "小袁AGI 小袁数字生命系统（全系统版）+通用人工智能"
slug: "xiaoyuan-agi-digital-life-system"
description: "Complete portable Xiaoyuan AGI digital-life harness for inspecting, verifying, and running a 61-module Python agent runtime, not a single prompt. Use for architecture audit, offline rule-sandbox trials, self-check, official-gate evidence review, and local deployment."
category: "Developer Tools"
framework: "Multi-Framework"
verification: listed
source: "https://github.com/xiaoyuanagi/xiaoyuan-agi-digital-life-system"
---

# 小袁AGI 小袁数字生命系统（全系统版）+通用人工智能

This listing is the marketplace descriptor for the complete **Xiaoyuan AGI Digital Life System (Full System)**. The canonical implementation is the public upstream repository, not a single prompt or thin persona template. Clone the whole repository to obtain `runtime/xiaoyuan_brain/` (61 Python runtime modules), `runtime/run_digital_life.py` unified entry, 88 pytest test files, configuration templates, the official-gate JSON evidence metadata, and the v7.56 capability report. The v1.1.2 release adds a zero-weight offline `RuleKernel + HetuYaoGate` sandbox (CLI and localhost-only HTTP demo), `allow_cloud=false` privacy default, an interactive consent gate before real external-cloud requests, and local detection/blocking of secrets in outgoing input.

Use this skill when the user asks to inspect, deploy, verify, or audit the whole Xiaoyuan system rather than a single writing prompt: explain the eight runtime layers, run the read-only self-check, reproduce the offline sandbox, distinguish external-cloud public self-test numbers from official gates, and report missing model weights, keys, or tests as `NOT_RUN` rather than inventing success. Boundaries are explicit: the repository contains no 5.25 GB GGUF weights, private chat state, or API keys; `official 0/7`, `G_in=false`, `G_out=false`, and `functional_life_candidate=false`. The v7.56 `114/120 = 95.00%` OpenBookQA dev120 result is a public-question external-cloud self-test (not official and not purely local). It does not claim achieved digital life, enlightenment, or ASI, and does not promise financial returns or manuscript acceptance. `F=v/ρ` is an action-diagnosis metaphor, not a physical law or earnings forecast. The MIT-licensed repository is the free entry point; optional long-term paid tiers operate externally under a limited-free-trial model.

## Installation

### Clone the full upstream system (recommended)

```bash
git clone https://github.com/xiaoyuanagi/xiaoyuan-agi-digital-life-system.git
cd xiaoyuan-agi-digital-life-system
python -m pip install -r requirements.txt
python scripts/system_selfcheck.py
python scripts/offline_sandbox.py --prompt "Write a Python function that adds two numbers" --family coding
```

For the full local 7B model, populate the model weights described in `INSTALL_AND_VERIFY.md`; the public repository intentionally ships only the portable control plane and evidence snapshot.

### Agent Skills CLI

```bash
npx skills add xiaoyuanagi/xiaoyuan-agi-digital-life-system
```

### Verify before use

Read `BOUNDARIES_AND_EVIDENCE.md`, `SYSTEM_ARCHITECTURE.md`, and `INSTALL_AND_VERIFY.md`. The offline sandbox binds `127.0.0.1:8787` only when `--serve` is selected and has no authentication, so never expose it publicly. Real external-cloud requests require both `modes.allow_cloud=true` and an interactive `python scripts/cloud_consent.py grant`; default behavior denies cloud access.
