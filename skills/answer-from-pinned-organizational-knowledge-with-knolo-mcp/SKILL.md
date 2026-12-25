---
name: "Answer from pinned organizational knowledge with Knolo MCP"
slug: "answer-from-pinned-organizational-knowledge-with-knolo-mcp"
description: "Search approved local Knowledge Images through MCP, retrieve policy-allowed passages, and return answers with object citations and query receipts."
verification: "security_reviewed"
source: "https://github.com/HiveForensics-AI/knolo-core/blob/386962ea771253944ed2f33ac99b098270770d76/plugins/knolo/skills/knolo/SKILL.md"
author: "HiveForensics-AI"
publisher_type: "organization"
category: "Data Extraction & Transformation"
framework: "MCP"
---

# Answer from pinned organizational knowledge with Knolo MCP

Search approved local Knowledge Images through MCP, retrieve policy-allowed passages, and return answers with object citations and query receipts.

## Prerequisites

Node.js >=20; npm/npx; MCP stdio client; @knolo/mcp@0.2.6; installed pinned V5 Knowledge Image and matching policy; writable audit directory

## Installation

Install or set up from the source-backed instructions:

Read plugins/knolo/skills/knolo/SKILL.md at revision 386962ea771253944ed2f33ac99b098270770d76 and load its retrieval guidance in your agent. Follow packages/mcp/llms-install.md at that revision: verify an existing image with npx -y @knolo/cli@6.2.13 verify /absolute/image.v5; obtain its file SHA-256 and stateRoot; configure absolute image/policy paths, authorized agents and principal, and writable auditDir in /absolute/knolo-mcp.json. Register a stdio MCP server with command npx and args ["-y", "@knolo/mcp@0.2.6", "--config", "/absolute/knolo-mcp.json"]. Use the mount without optional KAR/KITE blocks for this workflow. Never invent pins or alter the policy to bypass access controls. Package installation and runtime behavior were not tested in this metadata review.

- Source: https://github.com/HiveForensics-AI/knolo-core/blob/386962ea771253944ed2f33ac99b098270770d76/plugins/knolo/skills/knolo/SKILL.md

## Documentation

- https://github.com/HiveForensics-AI/knolo-core/blob/386962ea771253944ed2f33ac99b098270770d76/packages/mcp/llms-install.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/answer-from-pinned-organizational-knowledge-with-knolo-mcp/)
