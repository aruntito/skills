---
name: naming
description: "Name products, features, variables and files clearly. Use when naming anything users or teammates must understand, remember or search for. Covers product names; feature names describe user outcome, not internal implementation; code names reveal intent and units; no abbreviations only you know. For anyone doing naming with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "2.1.0"
---

# Naming Things

Names are user interface. Confusing names tax every future conversation.

## The method

1. Product names: short, spellable, ownable, conflict-checked.
2. Feature names describe user outcome, not internal implementation.
3. Code names reveal intent and units.
4. No abbreviations only you know.
5. Consistent vocabulary across product, docs and support.
6. Rename early when wrong.
7. Cost only grows.

## Rules

- Clever names that need explaining are not clever.
- Searchability is part of naming.
- Teach the reflex: outcome names, consistent, conflict-checked.

## Life reflex

Short, direct, memorable, searchable. Name says what it does, check collisions and meanings, rename early before it spreads.

## When to use this

Use naming when naming anything users or teammates must understand, remember or search for. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Name products, features, variables and files clearly.

**Why:** Names are user interface. Confusing names tax every future conversation. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when naming anything users or teammates must understand, remember or search for, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 7 method steps below in order, starting with: Product names: short, spellable, ownable, conflict-checked. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when naming anything users or teammates must understand, remember or search for. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** In support tickets where users describe a feature by the wrong word, in search boxes that return nothing, and in code reviews where a variable needs a comment to explain itself. The name has to survive being spoken on a call, typed from memory, and read six months later.

**Why yes:** Because clever names that need explaining are not clever, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A private script or a one-week experiment can carry a rough working name. Skipping conflict checks and vocabulary alignment for a product, API, or public feature is how you buy a rename later, when docs, URLs, and customer habits all resist.

## Diagram

```mermaid
flowchart TD
    S0["Product names"] --> S1["Feature names describe user outcome not in"] --> S2["Code names reveal intent and units"] --> S3["no abbreviations only you know"] --> S4["Consistent vocabulary across product docs"] --> S5["Rename early when wrong"] --> S6["cost only grows"]
```

Read it top to bottom. Each box in naming must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are naming anything users or teammates must understand, remember or search for. A careful run:

1. Product names: short, spellable, ownable, conflict-checked..
2. Feature names describe user outcome, not internal implementation..
3. Code names reveal intent and units..
4. No abbreviations only you know..
5. Consistent vocabulary across product, docs and support..
6. Rename early when wrong..
7. Cost only grows..

The output is the naming result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: clever names that need explaining are not clever.
- Ignoring this rule: searchability is part of naming.
- Ignoring this rule: teach the reflex: outcome names, consistent, conflict-checked.

## Finish checklist

- [ ] Product names: short, spellable, ownable, conflict-checked
- [ ] Feature names describe user outcome, not internal implementation
- [ ] Code names reveal intent and units
- [ ] No abbreviations only you know
- [ ] Consistent vocabulary across product, docs and support
- [ ] Rename early when wrong
- [ ] Cost only grows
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

Checklist items to pass: 10. Description length: 366 characters, written to trigger this skill and not its neighbours.

Plain rule for naming: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Name products, features, variables and files clearly.

Start here: Product names: short, spellable, ownable, conflict-checked.

You need before starting: the actual naming request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the naming work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Product names: short, spellable, ownable, conflict-checked | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: cost only grows | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (product names: short, spellable, ownable, conflict-checked.) because the output already looks finished.
- Rushing past step 2 (feature names describe user outcome, not internal implementation.) because the output already looks finished.
- Rushing past step 3 (code names reveal intent and units.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For naming, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (product names: short, spellable, ownable, conflict-checked), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches naming and anyone else sees the result, no. For a private draft nobody will act on, do step one (product names: short, spellable, ownable, conflict-checked) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For naming, the risky gap is usually: clever names that need explaining are not clever.

**How do I know it worked?** The last step is done and evidenced: cost only grows. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use naming when the request sounds like: "this work comes up", "help me with naming", or any task where skipping product names: short, spellable, ownable, conflict-checked would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For naming, the evidence must cover the final step: cost only grows.

## Before and after

Before: product names: short, spellable, ownable, conflict-checked skipped, output looks finished, mistakes surface late.
After naming: cost only grows is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair naming with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
