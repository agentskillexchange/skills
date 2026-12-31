---
name: "Review conflicting published metrics with DB-GPT’s query skill"
slug: "reconcile-published-business-metrics-db-gpt-query-skill"
description: "Resolve conflicting metric definitions, date attribution and join grain through DB-GPT's /nl2sql workflow, returning SQL, results and versioned citations."
verification: "security_reviewed"
source: "https://github.com/eosphoros-ai/DB-GPT/blob/5db2329e45a65caec84ddfcb945252777802d5b7/assets/suites/db-query/skills/nl2sql-precision/SKILL.md"
author: "DB-GPT / Eosphoros AI"
publisher_type: "organization"
category: "Data Extraction & Transformation"
framework: "Custom Agents"
---

# Review conflicting published metrics with DB-GPT’s query skill

Resolve conflicting metric definitions, date attribution and join grain through DB-GPT's /nl2sql workflow, returning SQL, results and versioned citations.

## Prerequisites

DB-GPT source deployment with db-query 1.1.0; configured model provider; selected read-only database connection; published Semantic Center definitions; core execution and approval gates

## Installation

Install or set up from the source-backed instructions:

Use a DB-GPT source checkout at revision 5db2329e45a65caec84ddfcb945252777802d5b7. Follow that revision's README source setup and review scripts/install/install.sh before running it against the checkout with --repo-dir. Configure a model-provider profile and start with uv run dbgpt start webserver --profile . Configure a read-only data source and publish the required Semantic Center definitions. Select Smart Data Query (db-query) and invoke /nl2sql with the measures and reporting period. Do not assume PyPI v0.8.3 includes this source revision's plugin behavior.

- Source: https://github.com/eosphoros-ai/DB-GPT/blob/5db2329e45a65caec84ddfcb945252777802d5b7/assets/suites/db-query/skills/nl2sql-precision/SKILL.md

## Documentation

- https://github.com/eosphoros-ai/DB-GPT/blob/5db2329e45a65caec84ddfcb945252777802d5b7/assets/suites/db-query/README.en.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/reconcile-published-business-metrics-db-gpt-query-skill/)
