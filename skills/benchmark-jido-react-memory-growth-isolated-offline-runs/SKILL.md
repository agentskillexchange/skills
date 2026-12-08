---
name: "Benchmark Jido ReAct memory growth with isolated offline runs"
slug: "benchmark-jido-react-memory-growth-isolated-offline-runs"
description: "Run Jido's deterministic ReAct memory benchmark and report round-count outcomes, graph growth and VM memory changes without calling a model provider."
github_stars: 1945
verification: "security_reviewed"
source: "https://github.com/agentjido/jido"
author: "agentjido"
publisher_type: "organization"
category: "Runbooks & Diagnostics"
framework: "Custom Agents"
tool_ecosystem:
  github_repo: "agentjido/jido"
  github_stars: 1945
---

# Benchmark Jido ReAct memory growth with isolated offline runs

Run Jido's deterministic ReAct memory benchmark and report round-count outcomes, graph growth and VM memory changes without calling a model provider.

## Prerequisites

Git; Elixir ~> 1.18 and compatible Erlang/OTP; Mix; pinned Jido source checkout and dependencies

## Installation

Install or set up from the source-backed instructions:

Clone https://github.com/agentjido/jido.git into a separate checkout, check out commit 0436cbafc94057e0a6e94149ac30a3b9b9ca21b4, and run mix deps.get using the repository's compatible Elixir/OTP toolchain. Run the benchmark from the repository root; adding the Hex dependency to another application alone does not install the source benchmark. Dependency installation needs network access; benchmark inference is offline.

- Source: https://github.com/agentjido/jido

## Documentation

- https://github.com/agentjido/jido/blob/0436cbafc94057e0a6e94149ac30a3b9b9ca21b4/README.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/benchmark-jido-react-memory-growth-isolated-offline-runs/)
