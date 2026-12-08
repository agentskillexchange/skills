---
name: "Find invoice evidence across read-only S3 and Gmail mounts with Mirage"
slug: "find-invoice-evidence-across-read-only-s3-and-gmail-mounts-with-mirage"
description: "Search an approved S3 prefix and Gmail date range through one read-only Mirage workspace, then return source-linked invoice references with explicit coverage gaps."
github_stars: 4024
verification: "security_reviewed"
source: "https://github.com/strukto-ai/mirage"
author: "Zecheng Zhang"
publisher_type: "Organization"
category: "Integrations & Connectors"
framework: "Multi-Framework"
tool_ecosystem:
  github_repo: "strukto-ai/mirage"
  github_stars: 4024
---

# Find invoice evidence across read-only S3 and Gmail mounts with Mirage

Search an approved S3 prefix and Gmail date range through one read-only Mirage workspace, then return source-linked invoice references with explicit coverage gaps.

## Prerequisites

Python >=3.12; mirage-ai with s3 extra; existing authorized AWS read credentials and Gmail read-only OAuth token; invoking agent/operator

## Installation

Install or set up from the source-backed instructions:

In a Python 3.12+ environment run: pip install "mirage-ai[s3]==0.1.1". PyPI maps this package exactly to strukto-ai/mirage. Follow the Python S3 and Gmail mount guides; configure existing credentials and explicit MountMode.READ for both mounts. Verify installed-version support against the pinned docs before using live data. No agent-framework extra is needed for Workspace.shell. Installation and authenticated runtime were not exercised in this review.

- Source: https://github.com/strukto-ai/mirage

## Documentation

- https://github.com/strukto-ai/mirage/blob/b103043dbf4c48e0aedee9a0766a5bbcc768b365/docs/python/quickstart.mdx

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/find-invoice-evidence-across-read-only-s3-and-gmail-mounts-with-mirage/)
