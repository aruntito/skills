---
name: docs-clear
description: "Write documentation people actually use. Use for READMEs, guides, help pages, API docs and internal runbooks that nobody reads or trusts. Covers First screen answers; examples before explanations; headings are questions or tasks, not internal team names; date or version anything that can go stale. For anyone doing docs clear with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.5.0"
---

# Docs People Read

Unread docs and missing docs cost the same. Structure is what makes people stay.

## The method

1. **First screen answers:** what is this, who is it for, how do I start in one command.
2. Examples before explanations; working code people can copy and run.
3. Headings are questions or tasks, not internal team names.
4. Date or version anything that can go stale; delete what is wrong.
5. One canonical home per topic, linked from everywhere else.
6. Test docs by following them literally on a clean setup.

## Rules

- If setup takes more than five minutes from the README, the README is the bug.
- Write for the reader's next action, not your architecture.
- Teach the reflex: start fast, examples first, tested literally.

## Craft reflex

Docs answer what, why, how, example and failure case. If a beginner cannot follow it cold, the doc is not finished.

## When to use this

Use docs-clear when for READMEs, guides, help pages, API docs and internal runbooks that nobody reads or trusts. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Write documentation people actually use.

**Why:** Unread docs and missing docs cost the same. Structure is what makes people stay. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when for READMEs, guides, help pages, API docs and internal runbooks that nobody reads or trusts, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: **First screen answers:** what is this, who is it for, how do I start in one command. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when for READMEs, guides, help pages, API docs and internal runbooks that nobody reads or trusts. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** The README first screen, the guide, help page, API doc or runbook itself is the test surface, followed literally on a clean setup with copy and run examples. It is judged by whether a new reader starts in one command within five minutes, and by whether support keeps answering the same question the docs were meant to settle.

**Why yes:** Because if setup takes more than five minutes from the README, the README is the bug, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** Personal scratch notes only the author will read this week can stay rough. Skipping the clean setup test for onboarding docs, API references or an incident runbook is false economy, because stale or wrong docs cost the same as missing docs and quietly destroy trust.

## Diagram

```mermaid
flowchart TD
    S0["First screen answers"] --> S1["Examples before explanations"] --> S2["Headings are questions or tasks not intern"] --> S3["Date or version anything that can go stale"] --> S4["One canonical home per topic linked from e"] --> S5["Test docs by following them literally on a"]
```

Read it top to bottom. Each box in docs clear must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are for READMEs, guides, help pages, API docs and internal runbooks that nobody reads or trusts. A careful run:

1. **First screen answers:** what is this, who is it for, how do I start in one command..
2. Examples before explanations; working code people can copy and run..
3. Headings are questions or tasks, not internal team names..
4. Date or version anything that can go stale; delete what is wrong..
5. One canonical home per topic, linked from everywhere else..
6. Test docs by following them literally on a clean setup..

The output is the docs-clear result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: if setup takes more than five minutes from the README, the README is the bug.
- Ignoring this rule: write for the reader's next action, not your architecture.
- Ignoring this rule: teach the reflex: start fast, examples first, tested literally.

## Finish checklist

- [ ] **First screen answers:** what is this, who is it for, how do I start in one command
- [ ] Examples before explanations; working code people can copy and run
- [ ] Headings are questions or tasks, not internal team names
- [ ] Date or version anything that can go stale; delete what is wrong
- [ ] One canonical home per topic, linked from everywhere else
- [ ] Test docs by following them literally on a clean setup
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 6. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Checklist items to pass: 9. Description length: 374 characters, written to trigger this skill and not its neighbours.

Plain rule for docs clear: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Write documentation people actually use.

Start here: **First screen answers:** what is this, who is it for, how do I start in one command.

You need before starting: the actual docs clear request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the docs clear work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: **First screen answers:** what is this, who is it for, how do I start in one command | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Test docs by following them literally on a clean setup | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (**First screen answers:** what is this, who is it for, how do I start in one command.) because the output already looks finished.
- Rushing past step 2 (examples before explanations; working code people can copy and run.) because the output already looks finished.
- Rushing past step 3 (headings are questions or tasks, not internal team names.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For docs-clear, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (**First screen answers:** what is this, who is it for, how do I start in one command), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches docs clear and anyone else sees the result, no. For a private draft nobody will act on, do step one (**First screen answers:** what is this, who is it for, how do I start in one command) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For docs-clear, the risky gap is usually: if setup takes more than five minutes from the README, the README is the bug.

**How do I know it worked?** The last step is done and evidenced: test docs by following them literally on a clean setup. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use docs-clear when the request sounds like: "this work comes up", "help me with docs clear", or any task where skipping **First screen answers:** what is this, who is it for, how do I start in one command would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For docs-clear, the evidence must cover the final step: test docs by following them literally on a clean setup.

## Before and after

Before: **First screen answers:** what is this, who is it for, how do I start in one command skipped, output looks finished, mistakes surface late.
After docs-clear: test docs by following them literally on a clean setup is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair docs-clear with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
