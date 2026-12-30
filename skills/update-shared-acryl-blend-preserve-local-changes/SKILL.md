---
name: "Update a shared ACRYL Blend while preserving local changes"
slug: "update-shared-acryl-blend-preserve-local-changes"
description: "Check a Blend-derived app for an upstream release, apply its documented update workflow and return a diff or a specific conflict handoff."
verification: "security_reviewed"
source: "https://github.com/acryldev/acryl/blob/a1c42d9a8917c4ab091336838924ba159ae2fc2c/framework/docs/framework/guides/share-blends.md"
author: "acryldev"
publisher_type: "community"
category: "Developer Tools"
framework: "Multi-Framework"
---

# Update a shared ACRYL Blend while preserving local changes

Check a Blend-derived app for an upstream release, apply its documented update workflow and return a diff or a specific conflict handoff.

## Prerequisites

Node.js >=22.19.0; npm; Git; @acryldev/blends 1.7.63; existing Blend-derived app with recorded origin; access to its upstream release

## Installation

Install or set up from the source-backed instructions:

Install Node.js >=22.19.0, npm and Git. Work inside an existing Blend-derived app with its origin retained in package.json. Invoke the inspected CLI with npx @acryldev/blends@1.7.63 update --check. Review and commit local work before an authorized update. No global package installation or public sharing is required for this workflow.

- Source: https://github.com/acryldev/acryl/blob/a1c42d9a8917c4ab091336838924ba159ae2fc2c/framework/docs/framework/guides/share-blends.md

## Documentation

- https://github.com/acryldev/acryl/blob/a1c42d9a8917c4ab091336838924ba159ae2fc2c/framework/docs/framework/guides/share-blends.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/update-shared-acryl-blend-preserve-local-changes/)
