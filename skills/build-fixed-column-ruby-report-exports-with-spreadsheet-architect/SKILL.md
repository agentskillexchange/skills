---
name: "Build fixed-column Ruby report exports with Spreadsheet Architect"
slug: "build-fixed-column-ruby-report-exports-with-spreadsheet-architect"
description: "Implement one Ruby or ActiveRecord report export with explicit columns, a local XLSX, ODS or CSV artifact, and fixture checks for the requested records."
github_stars: 1351
verification: "security_reviewed"
source: "https://github.com/westonganger/spreadsheet_architect"
author: "Weston Ganger"
publisher_type: "individual"
category: "Data Extraction & Transformation"
framework: "Multi-Framework"
tool_ecosystem:
  github_repo: "westonganger/spreadsheet_architect"
  github_stars: 1351
---

# Build fixed-column Ruby report exports with Spreadsheet Architect

Implement one Ruby or ActiveRecord report export with explicit columns, a local XLSX, ODS or CSV artifact, and fixture checks for the requested records.

## Prerequisites

Ruby, RubyGems, Bundler, a local editor and shell; an existing Rails/ActiveRecord application only for model-backed exports; Excel for the upstream-recommended workbook validation

## Installation

Install or set up from the source-backed instructions:

In the target Ruby project's Gemfile add gem 'spreadsheet_architect', '5.1.1', then run bundle install using that project's Ruby environment. Load it with require 'spreadsheet_architect' in the report task and run the task with bundle exec ruby path/to/report.rb. Rails applications can include SpreadsheetArchitect in the selected model as documented. Review the dependency change before installation; this intake did not install the gem.

- Source: https://github.com/westonganger/spreadsheet_architect

## Documentation

- https://github.com/westonganger/spreadsheet_architect/blob/bbcd6991e879b3d430957b0f437a4f429123d9fc/README.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/build-fixed-column-ruby-report-exports-with-spreadsheet-architect/)
