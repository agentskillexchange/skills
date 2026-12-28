---
name: "Audit Salesforce Profile deployment references with sfdx-hardis"
slug: "audit-salesforce-profile-deployment-references-with-sfdx-hardis"
description: "Run the noninteractive Profile-reference audit against an approved target org and classify missing, local-only and unverified components before deployment."
verification: "security_reviewed"
source: "https://github.com/hardisgroupcom/sfdx-hardis/blob/aec773c6c79afc9325261a5c910e85dd391b77bb/docs/hardis/project/audit/profile-references.md"
author: "Cloudity / Nicolas Vuillamy"
publisher_type: "Company"
category: "CI/CD Integrations"
framework: "Multi-Framework"
---

# Audit Salesforce Profile deployment references with sfdx-hardis

Run the noninteractive Profile-reference audit against an approved target org and classify missing, local-only and unverified components before deployment.

## Prerequisites

Node.js >=22.21.1; Salesforce CLI; sfdx-hardis 8.31.0; local Salesforce DX project; preauthorized target org with setup read access

## Installation

Install or set up from the source-backed instructions:

With Node.js >=22.21.1 and Salesforce CLI available, run sf plugins install sfdx-hardis@8.31.0 and confirm the version using sf plugins. Use an existing authenticated org alias; from the project root invoke sf hardis:project:audit:profile-references --agent --profiles Admin --target-org my-sandbox --json with approved Profile names and alias.

- Source: https://github.com/hardisgroupcom/sfdx-hardis/blob/aec773c6c79afc9325261a5c910e85dd391b77bb/docs/hardis/project/audit/profile-references.md

## Documentation

- https://github.com/hardisgroupcom/sfdx-hardis/blob/aec773c6c79afc9325261a5c910e85dd391b77bb/docs/hardis/project/audit/profile-references.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/audit-salesforce-profile-deployment-references-with-sfdx-hardis/)
