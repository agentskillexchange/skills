---
name: "Inspect Hopscotch Models and API Key Usage"
slug: "inspect-hopscotch-models-and-key-usage"
description: "Use the Hopscotch REST API with curl and jq to list the pinned provider/model ids a key can call, read each model's context window, output limit, endpoint families and listed rates, and report the configured key's spend and limits before choosing a model or reviewing costs."
verification: "listed"
source: "https://docs.hopscotchlabs.ai/integrations/overview"
category: "Monitoring & Alerts"
framework: "Claude Code"
---

# Inspect Hopscotch Models and API Key Usage

Use this workflow when a user wants to know which models their Hopscotch key can call, which endpoint a model is offered on, what a model lists as its context window, output limit and rates, or how much the configured key has spent. Hopscotch is an OpenAI-compatible LLM router at `https://api.hopscotchlabs.ai/v1`. Both calls below are read-only `GET` requests with `Authorization: Bearer $HOPSCOTCH_API_KEY`; neither runs a model.

## Inspect the current data

1. Confirm that `HOPSCOTCH_API_KEY` is set in the shell environment. If it is missing, explain that a key is created at https://platform.hopscotchlabs.ai/keys; do not ask for the key in chat and never print, log or write it to a file.
2. List the model ids the key can call. Ids are pinned as `provider/model`, split on the first slash (for example `z-ai/glm-5.3` or `google-aistudio/gemini-4-neon`). A bare id such as `glm-5.3` is rejected with HTTP 400 `model_id_not_pinned`, so always use the full id.

   ```bash
   curl -s https://api.hopscotchlabs.ai/v1/models \
     -H "Authorization: Bearer $HOPSCOTCH_API_KEY" | jq -r '.data[].id'
   ```

3. For one model, read its metadata object. It carries `endpoint_families` (for example `chat_completions`, `responses`, `messages`), `context_window_tokens`, `max_output_tokens`, and `input_rate_thousandths` / `output_rate_thousandths`, which are thousandths of a US dollar per million tokens (1400 means $1.40 per 1M tokens).

   ```bash
   curl -s https://api.hopscotchlabs.ai/v1/models \
     -H "Authorization: Bearer $HOPSCOTCH_API_KEY" \
     | jq '.data[] | select(.id == "z-ai/glm-5.3") | .. | objects | select(has("endpoint_families"))'
   ```

   Use the returned values; do not substitute remembered prices or infer a capability from a model's name. A model is only offered on the endpoint families it lists: calling it elsewhere returns HTTP 404 `model_not_available` naming the endpoint to use.
4. Read the configured key's spend and limits:

   ```bash
   curl -sS https://api.hopscotchlabs.ai/v1/key/usage \
     -H "Authorization: Bearer $HOPSCOTCH_API_KEY" \
     | jq 'if .error then (.error | {code, message, request_id} | halt_error(1))
           else {currency, usage, limit, limit_remaining, limit_reset, as_of} end'
   ```

   An error response (for example HTTP 401 `invalid_api_key` or 503 `balance_unavailable`) is an `error` object instead of usage fields. The filter prints its `code`, `message` and `request_id` to stderr and exits 1, so a failed read never looks like a usage object with null fields.

   `usage.today`, `usage.week` and `usage.month` are decimal strings in `currency`. `limit`, `limit_remaining` and `limit_reset` are `null` when the key has no spending limit. Report the `as_of` time with the totals. The figures cover this key only, not the account's other keys. A 503 with code `balance_unavailable` means the figures could not be read just then; retry later rather than reporting zero.
5. Keep a model's listed rate separate from the key's recorded spend, and keep each period separate. If a request fails or a field is missing, say so instead of estimating a total.

This workflow does not send chat, completion, embedding or image requests. Treat a later request to run a model as a separate, billable task. Embedding models (for example `cohere/embed-english-v3.0`) list `embeddings` in `endpoint_families` and are called at `/v1/embeddings`.

## Installation

### Direct repo/manual install

```bash
git clone https://github.com/agentskillexchange/skills.git
mkdir -p ~/.claude/skills
cp -R skills/skills/inspect-hopscotch-models-and-key-usage ~/.claude/skills/
```

The workflow needs `curl`, `jq` and a Hopscotch API key exported as `HOPSCOTCH_API_KEY`.

- Source: https://docs.hopscotchlabs.ai/integrations/overview
- Authentication: https://docs.hopscotchlabs.ai/get-started/authentication
