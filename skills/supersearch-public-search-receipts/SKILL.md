---
name: "SuperSearch Public Search Receipts"
slug: "supersearch-public-search-receipts"
description: "Collect bounded public source discovery across web, GitHub, Hacker News and arXiv with hermes-supersearch 0.13.0. Validate a supersearch.search.v1 receipt, preserve URL provenance, and disclose partial results and source failures before using evidence."
category: "Research & Scraping"
framework: "Codex"
verification: listed
source: "https://github.com/hermes-labs-ai/supersearch/tree/v0.13.0/skills/supersearch"
tool_ecosystem:
  github_repo: "hermes-labs-ai/supersearch"
---

# SuperSearch Public Search Receipts

## Install the skill

Copy this directory into the skill location supported by your agent runtime.
For Codex, from the cloned ASE repository:

```bash
mkdir -p ~/.agents/skills
cp -R skills/supersearch-public-search-receipts ~/.agents/skills/supersearch-public-search-receipts
```

The following workflow is adapted from the upstream v0.13.0 canonical skill
(Apache-2.0 license; Copyright 2026 Hermes Labs / Rolando Bosch).
The upstream license is retained in this directory. ASE metadata, installation instructions, and the bounded receipt controls
below adapt the released workflow for this catalog. Install the pinned CLI separately as described below.

## Released workflow

Use the pinned 0.13.0 runner below unless the installed CLI reports exactly
0.13.0. This catalog skill uses the single-search receipt workflow by default;
batch is an upstream capability with a separate schema.

For an ordinary public lookup, call:

```sh
supersearch search 'your query'
```

When several formulations would help, supply each one explicitly:

```sh
supersearch batch 'first search angle' 'second search angle' --deadline 12
```

If the installed command is unavailable, run the equivalent pinned command
through `uvx`:

```sh
uvx --from hermes-supersearch==0.13.0 supersearch search 'your query'
uvx --from hermes-supersearch==0.13.0 supersearch batch 'first angle' 'second angle'
```

Choose `--sources`, `--max-per-source`, or `--deadline` when the question calls
for a different source mix, depth, or time budget. Queries are sent to public
providers. Use public terms and keep private context local.

Inspect the results and their source statuses. Open relevant primary pages
before answering or acting. For batches, inspect `queries` and their receipts
to see which angles and providers returned evidence. A failed provider or an
unsent query gives no coverage for that part of the search. An exit code of
`3` means retrieval was unavailable. Use another query or a direct source
when the evidence is thin and the question warrants it.

For code integrations, use the released
[search schema](https://raw.githubusercontent.com/hermes-labs-ai/supersearch/v0.13.0/docs/search-receipt-v1.schema.json)
and [batch schema](https://raw.githubusercontent.com/hermes-labs-ai/supersearch/v0.13.0/docs/batch-receipt-v1.schema.json).

## Bounded receipt workflow

SuperSearch fans one query out to public search surfaces under one total
deadline and writes exactly one `supersearch.search.v1` JSON receipt to stdout
(https://github.com/hermes-labs-ai/supersearch). It needs no paid key and makes
no LLM call on this path. The receipt is search evidence, not an answer: never
present it as a verified fact, a summary of the truth, or a synthesis.

The query leaves the machine and is sent to the selected public services. Do
not put secrets, credentials, or private data in the query.

1. Pick a runner and keep it for every step. Prefer `uvx` (no install, no PATH
   change):
   ```
   uvx --from hermes-supersearch==0.13.0 supersearch search --version
   ```
   It must print `0.13.0`. If `uvx` is unavailable, use a throwaway venv:
   ```
   python3 -m venv .supersearch-venv
   .supersearch-venv/bin/python -m pip install hermes-supersearch==0.13.0 "jsonschema>=4.23"
   .supersearch-venv/bin/supersearch search --version
   ```
   Keep the exact `==0.13.0` pin. Use `supersearch search` for the structured
   receipt; `supersearch "<query>"` reaches the legacy positional
   command, which searches for the literal text and may call a local model.
   Only the `search` subcommand is the bounded, LLM-free path.

2. Run one bounded search. Use an explicit, limited source mix, a small
   per-source cap, and a total deadline. Pass the user's query as one
   single-quoted argument (escape any single quote inside it):
   ```
   uvx --from hermes-supersearch==0.13.0 supersearch search '<query>' \
     --sources ddg,hn,github,arxiv \
     --max-per-source 3 \
     --deadline 12 \
     > receipt.json
   ```
   Stay within these bounds unless the user asks otherwise: at most the four
   sources above, `--max-per-source` no higher than 5, `--deadline` no higher
   than 30 seconds. `supersearch search --list-sources` prints every
   registered source; some need a user-supplied credential or service. Source
   diagnostics go to stderr; stdout holds only the receipt.

   Exit codes: `0` receipt written (`ok`, `partial`, or `no_results`); `2`
   invalid request (bad source name or bound), no receipt; `3` receipt written
   with status `unavailable`. Run it once. Do not loop retries on failed
   sources; at most one bounded retry, otherwise report the partial receipt.

3. Validate the receipt against the published schema from the same release
   tag before using it:
   ```
   curl -fsSL -o search-receipt-v1.schema.json \
     https://raw.githubusercontent.com/hermes-labs-ai/supersearch/v0.13.0/docs/search-receipt-v1.schema.json
   uv run --no-project --with "jsonschema>=4.23" python - <<'PY'
   import json
   from jsonschema import Draft202012Validator, FormatChecker
   schema = json.load(open("search-receipt-v1.schema.json"))
   receipt = json.load(open("receipt.json"))
   errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(receipt))
   print("receipt valid" if not errors else "receipt INVALID")
   for error in errors:
       print("-", list(error.path), error.message)
   PY
   ```
   With the venv runner, use `.supersearch-venv/bin/python -` instead of
   `uv run ... python -`. If validation fails, report that and do not use
   the results.

4. Report the evidence using the product's own status meanings:
   - Receipt `status`: `ok` = results and every source completed; `partial` =
     usable results but at least one source was degraded, failed, or timed
     out; `no_results` = sources completed with zero matches; `unavailable` =
     source failures prevented any result.
   - Per source (`sources[]`): `completed`, `degraded`, `failed`, or
     `timed_out`, with `result_count` and `diagnostics`. A completed source
     with zero matches is not a failure.
   - State the receipt status and every source that was not `completed`
     before listing results. Never hide a `partial` receipt.
   - List results as rank, title, URL, and the `sources` that surfaced each
     one. Keep `query` and `retrieved_at`. Offer `receipt.json` as the
     artifact.

Constraints:
- Evidence only. Do not write a synthesized answer, verdict, or summary and
  attribute it to SuperSearch. If the user wants analysis, label it as your
  own reading of the listed URLs, which you have not verified by this step.
- A result, snippet, or source provenance does not prove truth, authorship,
  independence, freshness, or completeness; a completed search is not
  exhaustive.
- DDGS-backed results may come from a local cache for up to 24 hours. Set
  `SUPERSEARCH_CACHE_DIR` to keep cache writes in a chosen directory.
- Do not use the `verify`, `research`, or legacy positional commands from this
  skill; they are outside this bounded evidence path.
