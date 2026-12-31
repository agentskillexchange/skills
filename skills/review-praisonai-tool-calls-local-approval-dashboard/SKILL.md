---
name: "Review PraisonAI tool calls through a local approval dashboard"
slug: "review-praisonai-tool-calls-local-approval-dashboard"
description: "Attach a loopback HTTP approval backend to a PraisonAI Python agent, review proposed tool arguments, and approve or deny each gated call."
verification: "security_reviewed"
source: "https://github.com/MervinPraison/PraisonAI/blob/dd0798b4db0eb89b0ad3ce0e592ee7c76ce5770e/examples/approval/http_approval.py"
author: "Mervin Praison"
publisher_type: "individual"
category: "Security & Verification"
framework: "Custom Agents"
---

# Review PraisonAI tool calls through a local approval dashboard

Attach a loopback HTTP approval backend to a PraisonAI Python agent, review proposed tool arguments, and approve or deny each gated call.

## Prerequisites

Python 3.10–3.14; praisonaiagents 1.13.0; praisonai-bot 0.3.16; configured LLM provider; local browser; explicit bounded tool list

## Installation

Install or set up from the source-backed instructions:

In a virtual environment, run pip install praisonaiagents==1.13.0 praisonai-bot==0.3.16 and configure the chosen model provider. Import Agent from praisonaiagents, ApprovalConfig from praisonaiagents.approval, and HTTPApproval from praisonai_bot.bots. Set approval=ApprovalConfig(backend=HTTPApproval(host='127.0.0.1', port=8899), all_tools=True, timeout=300) on the bounded agent. Start a harmless task and review its local /approve/ URL before enabling consequential tools. Verify that denying a call prevents its execution in your environment.

- Source: https://github.com/MervinPraison/PraisonAI/blob/dd0798b4db0eb89b0ad3ce0e592ee7c76ce5770e/examples/approval/http_approval.py

## Documentation

- https://github.com/MervinPraison/PraisonAI/blob/dd0798b4db0eb89b0ad3ce0e592ee7c76ce5770e/examples/approval/README.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/review-praisonai-tool-calls-local-approval-dashboard/)
