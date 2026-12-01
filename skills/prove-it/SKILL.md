---
name: "Prove It (verify before claiming done)"
slug: "prove-it"
description: "Before an agent claims work is done, fixed, working or passing, run the smallest real check that could prove the claim wrong, show the evidence, and state exactly what was checked and what was not. A single-file habit skill for commits, pull requests and 'is it done?' moments."
verification: "listed"
source: "https://github.com/DeadInternetStudios/100x-engineer-skill"
category: "Code Quality & Review"
framework: "Claude Code"
---

# Prove It (verify before claiming done)

A claim without a check is a guess. Before you say done, run the check.
Most bad "done" messages share one shape: the work probably is fine, and
nobody can tell from the message whether it was ever tried. This skill is
the habit that fixes that. It takes two minutes and it is the whole
difference between a claim you have to take on faith and evidence you
can look at. It is a single
Markdown file with no scripts, no dependencies and no network access:
the agent names the claim, picks the smallest check that could prove it
wrong (a test that fails without the change and passes with it, a build,
running the thing itself, a screenshot for anything visual), runs that
check after the last edit, shows the output, and states the scope
plainly, including anything that stays unverified. It works with Claude
Code and any other agent that loads SKILL.md files.

## The rule

1. **Name the claim.** One sentence: what exactly is supposed to work now.
   "The login fix is in" is not a claim. "A user with a wrong password now
   sees the error message instead of a blank page" is.
2. **Pick the smallest check that could prove it wrong.** Reading the
   code again is not a check.
3. **Run it for real, after the last edit.** Show the output, or a short
   summary that says where the full output lives. Never report a result
   you did not see, and never reuse a result from before the last change.
4. **State the scope plainly.** "Checked X on Y" is honest. "The app
   works" from one passing test is not. If you used a formal check, say
   whether it was exhaustive, bounded or sampled, and on what model.
5. **Say what is unverified.** If a check cannot run here, name it, say
   why, and say what would settle it. An honest "not checked" beats a
   confident guess.

Match the check to the claim, smallest first:

| Claim | Smallest real check |
|---|---|
| A bug is fixed | Reproduce the bug on the old code, then show it gone on the new code |
| Code changed | The failing-then-passing test, or the existing suite for that area |
| A build or config change | Run the build or the command the config controls |
| Something visual | A screenshot, actually looked at, not just taken |
| A refactor changed nothing | The same tests, same results, before and after |
| Words only (docs, copy) | Say so. The check is names, links and commands spelled right |
| Data or migration | Row counts or a spot check against the source, before and after |

If the smallest check is expensive (a full end-to-end suite), run the
cheap one now and name the expensive one as unverified, with the command
that would run it.

End with one plain sentence: what was checked, on what, and what was
not checked. Like: "Ran the 42 unit tests on this commit, all pass; the
export flow is not checked."

## Common mistakes

- **Old green.** Reporting CI or tests from before the last change.
- **The test that cannot fail.** A new test that passes on the broken
  code too. Always watch it fail first, or say you did not.
- **Screenshot taken, not looked at.** The file existing is not evidence.
- **Happy path only.** Checking the case that already worked.
- **Effort as evidence.** "I spent an hour on it" proves nothing.
- **Scope creep in words.** One route checked, "the API works" claimed.

## Installation

### Direct from upstream (single file)

```bash
mkdir -p ~/.claude/skills/prove-it
curl -fL -o ~/.claude/skills/prove-it/SKILL.md \
  https://raw.githubusercontent.com/DeadInternetStudios/100x-engineer-skill/main/standalone/prove-it/SKILL.md
```

For Cursor, Codex and other agents, copy the same file into that agent's
skills directory instead.

### Direct repo/manual install

Clone the Agent Skill Exchange repository and copy this skill directory into the skill folder used by your agent runtime:

```bash
git clone https://github.com/agentskillexchange/skills.git
mkdir -p ~/.claude/skills
cp -R skills/skills/prove-it ~/.claude/skills/prove-it
```

Vendored from the [100x Engineer Skill](https://github.com/DeadInternetStudios/100x-engineer-skill) suite (MIT, upstream standalone `prove-it` v0.2.0). This skill works on its own; no other files needed.
