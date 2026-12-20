---
name: "Triage an interrupted Optio session before retrying agent work"
slug: "triage-interrupted-optio-session-before-retrying-agent-work"
description: "Inspect one existing pod or Local session, reconcile its recovery state with saved output and surviving work, and hand off a reconnect or retry decision."
github_stars: 1161
verification: "security_reviewed"
source: "https://github.com/jonwiggins/optio"
author: "jonwiggins"
publisher_type: "individual"
category: "Runbooks & Diagnostics"
framework: "Multi-Framework"
tool_ecosystem:
  github_repo: "jonwiggins/optio"
  github_stars: 1161
---

# Triage an interrupted Optio session before retrying agent work

Inspect one existing pod or Local session, reconcile its recovery state with saved output and surviving work, and hand off a reconnect or retry decision.

## Prerequisites

Existing Optio deployment, authorized HTTP client, access to the identified session and its recorded evidence

## Installation

Install or set up from the source-backed instructions:

Use an existing Optio installation for this inspection. For a separately authorized local deployment, upstream documents Docker Desktop with Kubernetes enabled, git clone https://github.com/jonwiggins/optio.git, cd optio, and ./scripts/setup-local.sh, followed by setup at http://localhost:30310. Deployment is a prerequisite, not part of session triage.

- Source: https://github.com/jonwiggins/optio

## Documentation

- https://github.com/jonwiggins/optio/blob/main/docs/production-eks.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/triage-interrupted-optio-session-before-retrying-agent-work/)
