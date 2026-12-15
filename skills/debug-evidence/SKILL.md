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

## When to use this

Use debug-evidence when when something is broken, flaky, slow or behaving differently than expected, when a fix did not work, or when an AI proposes changing code it has not run. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Debug software and systems with reproduction and evidence instead of guessing.

**Why:** Guessing at fixes is slower than proving the cause. Every unproven change adds a new unknown. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Founders, builders, creators, freelancers and teams using an AI agent for this work, and the AI itself, which needs explicit guardrails instead of vibes. Beginners get a safe default path; experienced operators get a checklist that catches the step they would have skipped under time pressure.

**How:** Follow the method in order: **Reproduce first.** Get the failure to happen on demand, smallest case possible. If you cannot reproduce it, say so and gather logs, versions and exact steps instead of patching; **One hypothesis, one change.** State what you believe is wrong and what evidence would prove it, before editing; **Read the actual error.** Full message, stack, logs and the code path involved. Summaries of errors hide the cause; **Check what changed.** Recent commits, deploys, config, data and dependencies. Most regressions have a birthday; **Fix at the cause, not the symptom.** If the fix is a workaround, label it as one and name the real cause still open; **Prove the fix.** Same reproduction now passes, related paths still work, and the test that would have caught it exists; **Report honestly.** Cause, fix, evidence, and what remains untested; **Reproduce first.** Get the failure to happen on demand, smallest case possible. If you cannot reproduce it, say so and gather logs, versions and exact steps instead of patching; **One hypothesis, one change.** State what you believe is wrong and what evidence would prove it, before editing; **Read the actual error.** Full message, stack, logs and the code path involved. Summaries of errors hide the cause; **Check what changed.** Recent commits, deploys, config, data and dependencies. Most regressions have a birthday; **Fix at the cause, not the symptom.** If the fix is a workaround, label it as one and name the real cause still open; **Prove the fix.** Same reproduction now passes, related paths still work, and the test that would have caught it exists; **Report honestly.** Cause, fix, evidence, and what remains untested. Each step produces evidence for the next; skipping a step is a decision that must be named, not an accident.

**When:** Use it when when something is broken, flaky, slow or behaving differently than expected, when a fix did not work, or when an AI proposes changing code it has not run. Earlier is cheaper: most corrections in this area cost ten times more after launch, sending, merging or publishing.

**Where:** In the repo, document, thread or product surface where the work actually lives, so the next person or agent finds the evidence in context, not in a chat that scrolls away.

**Why yes:** Because the cost is minutes of structure and the payoff is fewer reworks, fewer broken promises, and results another person can verify without trusting your memory.

**Why not:** Do not apply it mechanically to trivial, reversible, low-stakes tasks where the overhead exceeds the risk, and do not let the checklist replace judgement: if reality contradicts the method, name the contradiction, adapt, and record why.

## Diagram

```mermaid
flowchart TD
    S0["Reproduce first Get the failure to happen"] --> S1["One hypothesis one change State what you b"] --> S2["Read the actual error Full message stack l"] --> S3["Check what changed Recent commits deploys"] --> S4["Fix at the cause not the symptom If the fi"] --> S5["Prove the fix Same reproduction now passes"] --> S6["Report honestly Cause fix evidence and wha"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. **Reproduce first.** Get the failure to happen on demand, smallest case possible. If you cannot reproduce it, say so and gather logs, versions and exact steps instead of patching.
2. **One hypothesis, one change.** State what you believe is wrong and what evidence would prove it, before editing.
3. **Read the actual error.** Full message, stack, logs and the code path involved. Summaries of errors hide the cause.
4. **Check what changed.** Recent commits, deploys, config, data and dependencies. Most regressions have a birthday.
5. **Fix at the cause, not the symptom.** If the fix is a workaround, label it as one and name the real cause still open.
6. **Prove the fix.** Same reproduction now passes, related paths still work, and the test that would have caught it exists.
7. **Report honestly.** Cause, fix, evidence, and what remains untested.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Never claim fixed from absence of the error alone; absence after one try is not proof.
- Keep the broken state reproducible until the cause is known. Destroying evidence to feel productive is the expensive path.
- Teach the reflex in one line: reproduce, hypothesise, change one thing, prove it.

## Finish checklist

- [ ] Reproduce first Get the failure to happen
- [ ] One hypothesis one change State what you b
- [ ] Read the actual error Full message stack l
- [ ] Check what changed Recent commits deploys
- [ ] Fix at the cause not the symptom If the fi
- [ ] Prove the fix Same reproduction now passes
- [ ] Report honestly Cause fix evidence and wha
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 14. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Illustrative chart, effort against rework. This is a shape to think with, not measured data:

```mermaid
xychart-beta
    title "Structure early vs rework late (illustrative)"
    x-axis ["Skip steps", "Some steps", "Full method"]
    y-axis "Relative cost" 0 --> 10
    bar [9, 5, 2]
```

Plain rule: spend the small cost early, in the open, where it is cheap. Late fixes are private, rushed and expensive.

## Quick start

In one line: Debug software and systems with reproduction and evidence instead of guessing.

Start here: **Reproduce first.** Get the failure to happen on demand, smallest case possible. If you cannot reproduce it, say so and gather logs, versions and exact steps instead of patching.

You need before starting: the real request, the real audience or user, access to the place where the work lives, and permission for any step that sends, publishes, pays or deletes.

You get at the end: the finished work, the evidence it was checked, the open risks named, and the next step with an owner.

## Do and do not

| Do | Do not |
| --- | --- |
| Follow the steps in order and keep evidence | Skip steps silently and hope |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Stop and ask when permission is missing | Push through irreversible steps |

## Common mistakes

- Never claim fixed from absence of the error alone; absence after one try is not proof.
- Keep the broken state reproducible until the cause is known. Destroying evidence to feel productive is the expensive path.
- Teach the reflex in one line: reproduce, hypothesise, change one thing, prove it.

## If it goes wrong

Stop. Say what happened, what it affected, and what is still true. Fix the smallest cause first, verify again, and write the lesson into the checklist so the same failure cannot repeat quietly. Hiding a mistake costs more than the mistake.

## Questions people ask

**Is this overkill for small work?** For tiny reversible work, use the short version: first step, last check, done. For anything public, paid, sent in your name or hard to undo, use the full method.

**What if a step cannot be done?** Name it, say why, and get a decision. A named gap is manageable. A hidden gap is a future incident.

**How do I know it worked?** The finish checklist is complete and the live result matches the original request. Effort is not evidence.

## Related skills

Start with brief-first when the request is vague, think-first before acting, and verify-first before claiming anything is done. Then use the specialist skill for the task itself.
