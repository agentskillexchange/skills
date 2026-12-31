---
name: "Review disputed prior claims before saving agent memory"
slug: "check-disputed-prior-claims-before-saving-agent-memory"
description: "Use AgentOS's standalone premise guard to compare a claimed earlier agreement with retrieved records, review the reply, and gate the turn's memory write."
verification: "security_reviewed"
source: "https://github.com/framerslab/agentos/blob/3ba6ca1d9baee72b300baed4c34620d010f74b44/docs/safety/PREMISE_CONTRADICTION_GUARDRAIL.md"
author: "framerslab"
publisher_type: "community"
category: "Security & Verification"
framework: "Multi-Framework"
---

# Review disputed prior claims before saving agent memory

Use AgentOS's standalone premise guard to compare a claimed earlier agreement with retrieved records, review the reply, and gate the turn's memory write.

## Prerequisites

Node.js 22+ with ESM; @framers/agentos; configured verifier model or llm callback; authorized memory retrieval and persistence adapter

## Installation

Install or set up from the source-backed instructions:

Run npm install @framers/agentos@0.27.6 in the existing Node.js 22+ ESM application. Import createPremiseGuard from @framers/agentos/safety/guardrails. Connect a configured verifier provider or custom llm callback and pass retrieved evidence to guard.check. Connect persistence only through checked.allowMemoryWrite and checked.memory.messages. Validate the integration before enabling live writes.

- Source: https://github.com/framerslab/agentos/blob/3ba6ca1d9baee72b300baed4c34620d010f74b44/docs/safety/PREMISE_CONTRADICTION_GUARDRAIL.md

## Documentation

- https://github.com/framerslab/agentos/blob/3ba6ca1d9baee72b300baed4c34620d010f74b44/docs/safety/PREMISE_CONTRADICTION_GUARDRAIL.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/check-disputed-prior-claims-before-saving-agent-memory/)
