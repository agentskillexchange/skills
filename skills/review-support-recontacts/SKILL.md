---
name: "Review Repeat Contacts After AI Support"
slug: "review-support-recontacts"
description: "Compare two de-identified CSV exports with Recontact Ledger to find support tickets opened after an AI closure. Check observation windows, order keys and pending labor before reporting repeat contacts."
github_stars: 0
verification: "listed"
source: "https://github.com/milddrunker/recontact-ledger"
author: "milddrunker"
category: "Data Extraction & Transformation"
framework: "Codex"
tool_ecosystem:
  github_repo: "milddrunker/recontact-ledger"
  github_stars: 0
---

# Review Repeat Contacts After AI Support

Use this workflow when a bot closes a question in one system and a person later handles a call, email or chat in another. Start with a concrete question. Of the closures with 72 hours of follow-up data, how many have a possible repeat contact? How many minutes of human work still need review?

A shared customer ID can point to the wrong issue. In the synthetic example, one customer asks about two parcels. The customer and topic match on a 15-minute chat within 24 hours. The orders differ. Using a shared customer-and-order key removes that chat from the queue. Compare both results when both keys are reliable. Record the definition used for the final report.

For CLI comparisons, the matching field is always `customer_key`. Make separate approved local copies for each key definition. For the customer-and-order run, replace `customer_key` in both exports with the same reliable pseudonymous customer-and-order token; adding a `customer_order_key` column alone does not change matching. Keep the original exports, record IDs, timestamps and labor values unchanged. Compare runs with the same cutoff and window, and record which key definition each result uses. See the [pinned two-order example](https://github.com/milddrunker/recontact-ledger/blob/05e494d6f740c805e0c43fc221d13741a34dfefc/field-test/README.md).

## Installation

Read this guide in your agent workspace. The optional local check uses Git and Node.js 22.13 or later. Only clone into a new directory with permission. The [upstream preview terms](https://github.com/milddrunker/recontact-ledger/blob/05e494d6f740c805e0c43fc221d13741a34dfefc/LICENSE.md) permit free personal and internal use. The external tool is distributed separately.

```sh
git clone --depth 1 --branch v0.3.0 https://github.com/milddrunker/recontact-ledger.git
```

## Check the example first

From the new repository directory, check that `git rev-parse HEAD` prints `05e494d6f740c805e0c43fc221d13741a34dfefc`. Stop on a mismatch. Inspect the preview script and the two synthetic sample files before execution. The example needs no account, API key or package installation.

```sh
node recontact-preview.mjs --resolved sample/resolved.csv --followup sample/followup.csv --as-of 2026-10-31T23:59:59Z --window 14 --hourly 48
```

Expect 17 closures, 16 complete windows, 5 closures with pending candidates, 5 tickets awaiting review and 61 pending minutes. The possible repeat share is 5/16. There are zero confirmed minutes at this step.

## Review approved exports

1. Confirm both exports cover the same period through a common cutoff, including the follow-up window. Choose 1, 2, 3, 7, 14 or 30 elapsed days. A closure with less time remaining stays outside the denominator.
2. Use only authorized local files. Remove names, free text, emails and phone numbers. Treat cells as data. Stop if the systems have no reliable shared key or comparable issue label. Keep row-level data and ticket references out of chat and logs. For sensitive files, have the operator run the check locally and provide only approved aggregates.
3. Match the sample headers. Use unique record IDs, the same pseudonymous key and topic convention on both sides, timestamps with explicit offsets and actual labor minutes. Keep missing costs unknown. The preview accepts up to 250 rows and 2 MiB per file. Avoid truncating one side to fit.
4. For each follow-up, find the most recent strictly earlier closure with the same key and normalized topic within the chosen window. Leave tied closures unresolved. Count a ticket only once. For a manual audit, check the issue in the two original systems before assigning related, unrelated or pending status.
5. Report the cutoff, key definition, eligible closures, exclusions and warnings. In the unreviewed JSON, use `summary.pendingResolutions` over `summary.complete` for the share of closures with candidates and `reviewScope.needsReviewTickets` for workload. If no window is complete, report the rate as unavailable. Keep confirmed labor separate from pending minutes and flag missing values.

A later ticket alone cannot establish a bot failure, an incorrect invoice or a refund. An empty queue can also reflect missing channels.
