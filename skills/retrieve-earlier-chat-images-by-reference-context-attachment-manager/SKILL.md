---
name: "Retrieve earlier chat images by reference with Context Attachment Manager"
slug: "retrieve-earlier-chat-images-by-reference-context-attachment-manager"
description: "Keep earlier images as compact references in long agent chats, then retrieve the original image only when a visual question needs it."
verification: "security_reviewed"
source: "https://github.com/chipfighter/context-attachment-manager/blob/26ec9aebe5312e6d46ccc359d7b1dc02c881cb95/README.md"
author: "chipfighter"
publisher_type: "community"
category: "Developer Tools"
framework: "Multi-Framework"
---

# Retrieve earlier chat images by reference with Context Attachment Manager

Keep earlier images as compact references in long agent chats, then retrieve the original image only when a visual question needs it.

## Prerequisites

Supported agent host; Context Attachment Manager adapter and local engine; Node.js 24+ for documented manual Node adapters (Hermes uses its Python runtime); image-capable provider

## Installation

Install or set up from the source-backed instructions:

Follow upstream INSTALL.md for the actual host agent. For Claude Code, run claude plugin marketplace add chipfighter/context-attachment-manager, then claude plugin install codex-attachment-manager@codex-attachment-manager and start a new Code session. Without Codex installed, upstream requires Node.js 24+. For other hosts use their documented adapter setup and restart. Confirm image placeholders and retrieval are available before relying on the workflow.

- Source: https://github.com/chipfighter/context-attachment-manager/blob/26ec9aebe5312e6d46ccc359d7b1dc02c881cb95/README.md

## Documentation

- https://github.com/chipfighter/context-attachment-manager/blob/26ec9aebe5312e6d46ccc359d7b1dc02c881cb95/INSTALL.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/retrieve-earlier-chat-images-by-reference-context-attachment-manager/)
