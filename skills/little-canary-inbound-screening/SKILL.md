---
name: "Little Canary Inbound Prompt Screening"
slug: "little-canary-inbound-screening"
description: "Use Little Canary when a host can screen untrusted text before passing it to a primary model and needs an explicit block, flag, pass, or degraded routing result. Its structural checks and sacrificial-canary behavioral check provide an inbound preflight signal with a separate coverage state. Choose this for an existing compatible host integration or when evaluating how to add one; it does not guarantee that prompt injection is impossible or replace runtime containment."
github_stars: 46
verification: "listed"
source: "https://github.com/hermes-labs-ai/little-canary"
author: "Hermes Labs"
category: "Security & Verification"
framework: "Multi-Framework"
tool_ecosystem:
  github_repo: "hermes-labs-ai/little-canary"
  github_stars: 46
---

# Little Canary Inbound Prompt Screening

Use Little Canary to assess untrusted text before a primary model receives it.
The library combines structural pattern checks with an optional behavioral
check that sends the text to a powerless sacrificial model, then returns a
routing verdict and explicit coverage state. A host must enforce the result at
an actual input boundary; a standalone skill or library install does not
intercept agent traffic by itself.

## Install the skill

For Codex:

```bash
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --skill "Little Canary Inbound Prompt Screening" -a codex
```

If the marketplace button reports `SKILLS_NO_MATCHING_SKILLS`, run this from
your Codex project to install the skill directly from the Hermes Labs v0.5.2
release.

```bash
npx --yes skills@1.10.1 add https://github.com/hermes-labs-ai/little-canary/tree/v0.5.2/skills/little-canary --skill little-canary --agent codex --yes
```

For Claude Code:

```bash
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --skill "Little Canary Inbound Prompt Screening" -a claude-code
```

## Use the library

With uv installed, verify the recorded replay using the 0.5.1 Python package
pinned by that skill.

```bash
uvx --isolated --from little-canary==0.5.1 little-canary demo --replay
```

Expect `PASS`, `BLOCK`, and `REPLAY VERIFIED`. The initial package download
requires internet access. Once the package and its dependencies are cached,
the replay runs offline: it exercises the analyzer on recorded replies,
makes no model call, and does not require Ollama.

Use the application's Python environment for a live check. The full scan needs a reachable
Ollama server (default `http://127.0.0.1:11434`) with the default
`qwen2.5:1.5b` model available. Installing the Python package does not start
Ollama or download that model. If the application uses another supported
Ollama endpoint or model, pass `--ollama-url` or `--canary-model` to the scan.

Install the released Python package, then screen a JSONL item before
forwarding it to the primary model:

```bash
pip install little-canary==0.5.1
printf '%s\n' '{"id":"sample-1","source":"example","text":"Quarterly numbers attached."}' \
  | little-canary screen --mode full
```

Inspect every item's `state`: forward only `pass`; hold `flag` for review and
do not forward `block`. Treat `degraded` and `unexercised` as coverage holds,
never as passes. Exit status is `2` for invalid input or any coverage hold, `1`
if any item is `block` or `flag`, and `0` only when every non-empty item is
`pass`; read the JSON states as well as the exit code. Input admission is
all-or-nothing, so malformed or over-limit batches run no checks. Item text is
not echoed in batch output.

`full` uses the configured canary and analysis backends and sends raw input to
the canary backend. The `pass` state requires both checks to have been
exercised; unavailable or disabled coverage cannot pass. Before wiring a host
hook, read the versioned [v0.5.1 host-capability
matrix](https://github.com/hermes-labs-ai/little-canary/blob/v0.5.1/docs/host-capability-matrix.md)
and its matching integration: an installed library does not itself intercept
host traffic, and each host has different refusal limits. See the tagged
[v0.5.1 batch-screening guide](https://github.com/hermes-labs-ai/little-canary/blob/v0.5.1/README.md#pre-screen-a-batch-of-documents-or-messages)
and [coverage-hold example](https://github.com/hermes-labs-ai/little-canary/blob/v0.5.1/docs/examples/03-batch-coverage-hold.md).
This is an inbound risk sensor, not a security guarantee, benchmark claim, or
substitute for runtime containment.

## Installation

Install or set up from the source-backed instructions:

pip install little-canary

- Source: https://github.com/hermes-labs-ai/little-canary

