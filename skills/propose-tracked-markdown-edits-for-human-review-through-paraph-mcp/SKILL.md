---
name: "Propose tracked Markdown edits for human review through Paraph MCP"
slug: "propose-tracked-markdown-edits-for-human-review-through-paraph-mcp"
description: "Review one Paraph document over MCP, submit scoped tracked suggestions and comments, and leave acceptance and approval to people."
verification: "security_reviewed"
source: "https://github.com/mr-karan/paraph/blob/aa4bd5c5639a255d0edcb10220ff8eb7e5fa7da1/docs/mcp-agents.md"
author: "mr-karan"
publisher_type: "community"
category: "Calendar, Email & Productivity"
framework: "MCP"
---

# Propose tracked Markdown edits for human review through Paraph MCP

Review one Paraph document over MCP, submit scoped tracked suggestions and comments, and leave acceptance and approval to people.

## Prerequisites

Existing Paraph instance; HTTP MCP client or upstream paraph stdio bridge; document-scoped Suggest token

## Installation

Install or set up from the source-backed instructions:

Deploy Paraph separately using the upstream self-hosting guide or use an existing instance. At /settings/tokens create a document-scoped token with a Suggest role ceiling. Connect a remote MCP client to https://your-instance/mcp with Authorization: Bearer stored in its secret store or environment. For stdio, install an upstream release binary, configure PARAPH_URL and PARAPH_TOKEN and run paraph mcp through the client. Verify live tools/list schemas, then read the document before proposing changes. No installation or runtime test was performed during metadata verification.

- Source: https://github.com/mr-karan/paraph/blob/aa4bd5c5639a255d0edcb10220ff8eb7e5fa7da1/docs/mcp-agents.md

## Documentation

- https://github.com/mr-karan/paraph/blob/aa4bd5c5639a255d0edcb10220ff8eb7e5fa7da1/docs/mcp-agents.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/propose-tracked-markdown-edits-for-human-review-through-paraph-mcp/)
