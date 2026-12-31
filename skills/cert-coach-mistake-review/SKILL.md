---
name: "Cert Coach Mistake Review"
slug: "cert-coach-mistake-review"
description: "Revisit a missed Claude certification practice question with Cert Coach, or use practice_set and check_answers on its public MCP server for a fresh drill in the same domain."
category: "Templates & Workflows"
framework: "Claude Code"
verification: listed
source: "https://github.com/hculap/claude-certified-architect-practice-exam"
---

# Cert Coach Mistake Review

Use this when a learner says something like “I knew the answer after seeing it. Can I spot the same mistake in a different question?” Ask which practice exam they took and which decision tripped them up. Work from unofficial practice material. Keep real exam questions out of the conversation.

## Choose a source

- **Saved attempts.** Use the learner’s local [Cert Coach](https://github.com/hculap/claude-certified-architect-practice-exam#study-with-a-coach-in-your-ai-agent) installation. Stay in the same working directory as the original session and keep its `CERT_COACH_HOME` setting, if any. Set `COACH` to the full path of the installed `scripts/coach.py`. Run `python3 "$COACH" status EXAM` with the selected exam ID. Start `python3 "$COACH" start EXAM --mode review` for missed or due questions. If a set is open, offer to resume it with `next`. Leave it intact unless the learner wants to close it. If nothing is due, offer practice in their chosen domain.
- **Fresh questions in chat.** With the learner’s permission, use the public MCP connection below. It receives the exam, question numbers and answer choices. Keep local history, personal notes and exam dates on the learner’s device. The remote service cannot see the local review queue.

## Run the drill

Show the scenario and choices without the key. Ask the learner to pick an answer and point to the detail that decided it. Keep their reasoning in the conversation.

For local review, pass the displayed ID and their choice to `python3 "$COACH" answer ID LETTERS`. For an explicit local skip, pass `skip` in place of `LETTERS`. Use `python3 "$COACH" next` to continue and `python3 "$COACH" finish` to close the set. For MCP, call `practice_set` with `exam`, narrowing by `domain` when known. Show each question separately. Keep the question numbers returned by the tool. When the learner finishes or stops after answering, call `check_answers` once with the same `exam` and an `answers` array of `{number, answer}` pairs. Use an empty answer for an explicit skip. Omit questions the learner has never seen. Never send local IDs as remote question numbers.

If the tool returns a summary, show it once. For a missed item, use its explanation to identify the detail the learner overlooked. Ask what would have to change for their original choice to fit. Offer a fresh question from the same domain. For MCP, pass the numbers already seen on this exam in `exclude`. If the pool is exhausted, say so and offer another topic.

## Installation

This guide needs either the complete upstream skill with Python or an MCP connection. The question files stay upstream. Szymon Paluch’s free practice tools are independent of Anthropic and may link to his optional paid program.

### Claude Code

To add this review guide to Claude Code, run these commands from the project root. They stop if the checkout or installed skill already exists, including a symlink. Review an existing copy before choosing another unused destination.

```bash
slug='cert-coach-mistake-review' &&
test ! -e ase-catalog && test ! -L ase-catalog &&
test ! -e ".claude/skills/$slug" && test ! -L ".claude/skills/$slug" &&
git clone --filter=blob:none --sparse https://github.com/agentskillexchange/skills.git ase-catalog &&
git -C ase-catalog sparse-checkout set "skills/$slug" &&
test -f "ase-catalog/skills/$slug/SKILL.md" &&
mkdir -p .claude/skills &&
mkdir ".claude/skills/$slug" &&
cp -R "ase-catalog/skills/$slug/." ".claude/skills/$slug/"
```

For local progress, follow the [upstream installation instructions](https://github.com/hculap/claude-certified-architect-practice-exam#study-with-a-coach-in-your-ai-agent). For remote practice, add the [hosted server](https://registry.modelcontextprotocol.io/v0.1/servers/com.szymonpaluch%2Fmcp/versions/latest) in Claude Code.

```bash
claude mcp add --transport http cert-coach https://szymonpaluch.com/mcp
```
