---
name: "Summarize selected WhatsApp conversations through GOWA MCP"
slug: "summarize-selected-whatsapp-conversations-through-gowa-mcp"
description: "Read an authorized set of WhatsApp chats through GOWA MCP and return a message-referenced summary, pending questions, and history gaps."
verification: "security_reviewed"
source: "https://github.com/aldinokemal/go-whatsapp-web-multidevice/blob/c7f2e59ddcdcad20b16c799989ecc4aabe7f345c/docs/mcp.md"
author: "Aldino Kemal"
publisher_type: "individual"
category: "Calendar, Email & Productivity"
framework: "MCP"
---

# Summarize selected WhatsApp conversations through GOWA MCP

Read an authorized set of WhatsApp chats through GOWA MCP and return a message-referenced summary, pending questions, and history gaps.

## Prerequisites

GOWA server with an already linked WhatsApp device; authenticated streamable-HTTP MCP client

## Installation

Install or set up from the source-backed instructions:

Install an upstream GOWA binary or container from the official release instructions and run its REST service (./whatsapp rest), which includes MCP at /mcp. Link the authorized device through GOWA's documented setup. Configure the MCP endpoint and authentication in the client, select the device explicitly, and verify tool discovery. Check the server version and device policy first. For a protected device, use its Device API key with only whatsapp:read. Basic Auth and OAuth cannot access that device. For an unprotected device, use OAuth limited to that device and whatsapp:read, not Basic Auth. Do not rely on OAuth scopes in GOWA v9. Limit chats and dates separately; read access can include media. No separate MCP package is needed.

- Source: https://github.com/aldinokemal/go-whatsapp-web-multidevice/blob/c7f2e59ddcdcad20b16c799989ecc4aabe7f345c/docs/mcp.md

## Documentation

- https://github.com/aldinokemal/go-whatsapp-web-multidevice/blob/c7f2e59ddcdcad20b16c799989ecc4aabe7f345c/docs/mcp.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/summarize-selected-whatsapp-conversations-through-gowa-mcp/)
