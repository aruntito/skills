---
name: debug-evidence
description: "Debug software and systems with reproduction and evidence instead of guessing. Use when something is broken, flaky, slow or behaving differently than expected, when a fix did not work, or when an AI proposes changing code it has not run. Covers Reproduce first.** Get the failure to happen on demand, smallest; One hypothesis, one change.** State what you believe is wrong and; Read the actual error.** Full message, stack, logs and the code; Check what changed.** Recent commits, deploys, config, data and. For anyone doing debug evidence with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.4.0"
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

## Operator reflex

Reproduce first, read logs and actual state, change one variable at a time, and prove the fix on the failing case before claiming resolved.

## When to use this

Use debug-evidence when something is broken, flaky, slow or behaving differently than expected, when a fix did not work, or when an AI proposes changing code it has not run. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Debug software and systems with reproduction and evidence instead of guessing.

**Why:** Guessing at fixes is slower than proving the cause. Every unproven change adds a new unknown. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when something is broken, flaky, slow or behaving differently than expected, when a fix did not work, or when an AI proposes changing code it has not run, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 7 method steps below in order, starting with: **Reproduce first.** Get the failure to happen on demand, smallest case possible. If you cannot reproduce it, say so and gather logs, versions and exact steps instead of patching. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when something is broken, flaky, slow or behaving differently than expected, when a fix did not work, or when an AI proposes changing code it has not run. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** Proof sits in the smallest reproduction case, the full error message and stack trace, the logs, and the recent commits or deploys that changed the behaviour. It is judged in the pull request or incident thread where the same reproduction fails before the fix and passes after, with the cause stated plainly.

**Why yes:** Because never claim fixed from absence of the error alone; absence after one try is not proof, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** An obvious typo or known config mistake with an instant check does not need the full ceremony. Guessing at a flaky, slow or production failure is false economy, and patching code an AI has not run can mask the real cause while adding a new unknown on top of the old one.

## Diagram

```mermaid
flowchart TD
    S0["Reproduce first Get the failure to happen"] --> S1["One hypothesis one change State what you b"] --> S2["Read the actual error Full message stack l"] --> S3["Check what changed Recent commits deploys"] --> S4["Fix at the cause not the symptom If the fi"] --> S5["Prove the fix Same reproduction now passes"] --> S6["Report honestly Cause fix evidence and wha"]
```

Read it top to bottom. Each box in debug evidence must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are something is broken, flaky, slow or behaving differently than expected, when a fix did not work, or when an AI proposes changing code it has not run. A careful run:

1. **Reproduce first.** Get the failure to happen on demand, smallest case possible. If you cannot reproduce it, say so and gather logs, versions and exact steps instead of patching..
2. **One hypothesis, one change.** State what you believe is wrong and what evidence would prove it, before editing..
3. **Read the actual error.** Full message, stack, logs and the code path involved. Summaries of errors hide the cause..
4. **Check what changed.** Recent commits, deploys, config, data and dependencies. Most regressions have a birthday..
5. **Fix at the cause, not the symptom.** If the fix is a workaround, label it as one and name the real cause still open..
6. **Prove the fix.** Same reproduction now passes, related paths still work, and the test that would have caught it exists..
7. **Report honestly.** Cause, fix, evidence, and what remains untested..

The output is the debug-evidence result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: never claim fixed from absence of the error alone; absence after one try is not proof.
- Ignoring this rule: keep the broken state reproducible until the cause is known. Destroying evidence to feel productive is the expensive path.
- Ignoring this rule: teach the reflex in one line: reproduce, hypothesise, change one thing, prove it.

## Finish checklist

- [ ] **Reproduce first.** Get the failure to happen on demand, smallest case possible. If you cannot reproduce it, say so and gather logs, versions and exact steps instead of patching
- [ ] **One hypothesis, one change.** State what you believe is wrong and what evidence would prove it, before editing
- [ ] **Read the actual error.** Full message, stack, logs and the code path involved. Summaries of errors hide the cause
- [ ] **Check what changed.** Recent commits, deploys, config, data and dependencies. Most regressions have a birthday
- [ ] **Fix at the cause, not the symptom.** If the fix is a workaround, label it as one and name the real cause still open
- [ ] **Prove the fix.** Same reproduction now passes, related paths still work, and the test that would have caught it exists
- [ ] **Report honestly.** Cause, fix, evidence, and what remains untested
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 7. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Checklist items to pass: 10. Description length: 587 characters, written to trigger this skill and not its neighbours.

Plain rule for debug evidence: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Debug software and systems with reproduction and evidence instead of guessing.

Start here: **Reproduce first.** Get the failure to happen on demand, smallest case possible. If you cannot reproduce it, say so and gather logs, versions and exact steps instead of patching.

You need before starting: the actual debug evidence request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the debug evidence work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: **Reproduce first.** Get the failure to happen on demand, smallest case possible. If you cannot reproduce it, say so and gather logs, versions and exact steps instead of patching | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: **Report honestly.** Cause, fix, evidence, and what remains untested | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (**Reproduce first.** Get the failure to happen on demand, smallest case possible. If you cannot reproduce it, say so and gather logs, versions and exact steps instead of patching.) because the output already looks finished.
- Rushing past step 2 (**One hypothesis, one change.** State what you believe is wrong and what evidence would prove it, before editing.) because the output already looks finished.
- Rushing past step 3 (**Read the actual error.** Full message, stack, logs and the code path involved. Summaries of errors hide the cause.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For debug-evidence, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (**Reproduce first.** Get the failure to happen on demand, smallest case possible. If you cannot reproduce it, say so and gather logs, versions and exact steps instead of patching), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches debug evidence and anyone else sees the result, no. For a private draft nobody will act on, do step one (**Reproduce first.** Get the failure to happen on demand, smallest case possible. If you cannot reproduce it, say so and gather logs, versions and exact steps instead of patching) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For debug-evidence, the risky gap is usually: never claim fixed from absence of the error alone; absence after one try is not proof.

**How do I know it worked?** The last step is done and evidenced: **Report honestly.** Cause, fix, evidence, and what remains untested. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use debug-evidence when the request sounds like: "a fix did not work, or when an AI proposes changing code it has not run", "help me with debug evidence", or any task where skipping **Reproduce first.** Get the failure to happen on demand, smallest case possible. If you cannot reproduce it, say so and gather logs, versions and exact steps instead of patching would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For debug-evidence, the evidence must cover the final step: **Report honestly.** Cause, fix, evidence, and what remains untested.

## Before and after

Before: **Reproduce first.** Get the failure to happen on demand, smallest case possible. If you cannot reproduce it, say so and gather logs, versions and exact steps instead of patching skipped, output looks finished, mistakes surface late.
After debug-evidence: **Report honestly.** Cause, fix, evidence, and what remains untested is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair debug-evidence with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
