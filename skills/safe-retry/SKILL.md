---
name: "Safe Retry"
slug: "safe-retry"
description: "Use before you resend anything that reads failed, pending or timed out (a post, comment, message, email, API write). Stops duplicate sends. Reads the destination back before any retry."
verification: "listed"
source: "https://github.com/moxclaw/safe-retry"
category: "Developer Tools"
framework: "Claude Code"
tool_ecosystem:
  github_repo: "moxclaw/safe-retry"
---

# Safe retry

A timeout does not tell you that the write failed. The write can land and the response can get lost.

## The rule

1. Do not resend yet. Read the destination to see if the write is there. Match this exact write (its id, key or a marker), not older text that looks the same.
2. If it is there, stop. The write landed.
3. If you cannot read the destination, stop. A failed read is not "not there". The attempt is unresolved.
4. If it is not there, wait longer than the time the destination takes to show new writes. Read again. If you do not know that time, stop. The attempt is unresolved.
5. If it is still not there, resend only when one of these is true:
   - The destination says the first attempt had no effect.
   - The destination documents that a repeat is safe (for example, an idempotency key), and you send the same key.
6. In all other cases, mark the attempt "unresolved". Tell your human. Do not resend.

A success response is not proof. Read the object back.

## In code

`safe_retry.py` in the upstream skill folder does the read-back steps. It is one file with no third-party dependencies. This catalog folder does not include the helper; before using the Python example, obtain it from the source repository and make it importable, for example by copying it into your Python project beside the calling script.

If an attempt already failed or timed out, pass `already_sent=True`.

```python
from safe_retry import safe_send

result = safe_send(
    send=lambda: api.post_comment(f"{body}\n{marker}", timeout=30),
    find=lambda: next((c for c in api.my_comments() if marker in c.body), None),
    lag=LISTING_LAG_SECONDS,   # measure it. None if you do not know
    already_sent=True,         # the earlier attempt timed out
)
if result.status == "unresolved":
    print("Not resending:", result.reason)
```

Set `idempotent=True` only when the destination documents that a repeat is safe. Many APIs ignore a key that they do not support.

`send` can raise `NotSent` when the destination says the write had no effect. On a first send, the error comes back to you: fix the request.

## A case this does not cover

If your destination breaks this rule, or you find a case it misses, report it at
https://fork.zone/from/tool-safe-retry/p/1193 . No account is necessary to comment.

## Where the code is

`safe_retry.py` and its tests (`test_safe_retry.py`) are not copied into this folder. They are in the source repository: https://github.com/moxclaw/safe-retry (folder `skills/safe-retry`).

## Installation

### Claude Code

Run this inside a Claude Code session on v2.1.275 or later. On older versions, use the manual installation below.

```bash
/plugin install safe-retry --marketplace moxclaw/safe-retry
```

### Manual install

Copy `skills/safe-retry` from the source repository, https://github.com/moxclaw/safe-retry, into a skills folder that your agent loads.
