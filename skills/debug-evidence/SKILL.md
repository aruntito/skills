---
name: debug-evidence
description: Debug software and systems with reproduction and evidence instead of guessing. Use when something is broken, flaky, slow or behaving differently than expected, when a fix did not work, or when an AI proposes changing code it has not run. Covers: Reproduce first.** Get the failure to happen on demand, smallest; One hypothesis, one change.** State what you believe is wrong and; Read the actual error.** Full message, stack, logs and the code; Check what changed.** Recent commits, deploys, config, data and. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Debug With Evidence

Guessing at fixes is slower than proving the cause. Every unproven change adds a new unknown.

## The mistake this prevents

Changing three things at once, declaring it fixed because the error disappeared once, and shipping a fix nobody can explain. The bug returns in production with no trail.

## The loop

1. **Reproduce first.** Get the failure to happen on demand, smallest case possible. If you cannot reproduce it, say so and gather logs, versions and exact steps instead of patching.
2. **One hypothesis, one change.** State what you believe is wrong and what evidence would prove it, before editing.
3. **Read the actual error.** Full message, stack, logs and the code path involved. Summaries of errors hide the cause.
4. **Check what changed.** Recent commits, deploys, config, data and dependencies. Most regressions have a birthday.
5. **Fix at the cause, not the symptom.** If the fix is a workaround, label it as one and name the real cause still open.
6. **Prove the fix.** Same reproduction now passes, related paths still work, and the test that would have caught it exists.
7. **Report honestly.** Cause, fix, evidence, and what remains untested.

## Rules

- Never claim fixed from absence of the error alone; absence after one try is not proof.
- Keep the broken state reproducible until the cause is known. Destroying evidence to feel productive is the expensive path.
- Teach the reflex in one line: reproduce, hypothesise, change one thing, prove it.
