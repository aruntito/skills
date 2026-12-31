---
name: refactor-safe
description: "Refactor code without breaking behaviour. Use when cleaning legacy areas, preparing features, or when AI rewrites large code unsupervised. Covers tests or characterisation checks before touching; small steps, each committed green; never refactor and feature in one change; rename and extract before rewriting. For anyone doing refactor safe with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "2.1.0"
---

# Refactoring Safe

Refactoring changes structure, not behaviour. Prove behaviour stayed.

## The method

1. Tests or characterisation checks before touching.
2. Small steps, each committed green.
3. Never refactor and feature in one change.
4. Rename and extract before rewriting.
5. Deletion is the best refactor.
6. Review diff for accidental behaviour changes line by line.
7. Stop when the next feature is easier.
8. Perfection is not the goal.

## Rules

- Big-bang rewrites fail quietly for months.
- No tests means refactor is gambling.
- Teach the reflex: tests first, small steps, behaviour proven.

## Life reflex

Tests first, small steps, behaviour unchanged, diff reviewed. Refactor when change is coming, never big bang rewrite without proof.

## When to use this

Use refactor-safe when cleaning legacy areas, preparing features, or when AI rewrites large code unsupervised. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Refactor code without breaking behaviour.

**Why:** Refactoring changes structure, not behaviour. Prove behaviour stayed. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when cleaning legacy areas, preparing features, or when AI rewrites large code unsupervised, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 8 method steps below in order, starting with: Tests or characterisation checks before touching. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when cleaning legacy areas, preparing features, or when AI rewrites large code unsupervised. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** In the green test run before and after, in small committed diffs, and in the line-by-line review of the legacy module the next feature has to touch. Behaviour staying identical is the claim, and those artefacts are where it is proven.

**Why yes:** Because big-bang rewrites fail quietly for months, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** Renaming a local variable in a well tested file needs no ceremony. In untested legacy code or a large AI rewrite, skipping characterisation checks and mixing in a feature means nobody can tell a cleanup from a quiet behaviour change.

## Diagram

```mermaid
flowchart TD
    S0["Tests or characterisation checks before to"] --> S1["Small steps each committed green"] --> S2["never refactor and feature in one change"] --> S3["Rename and extract before rewriting"] --> S4["deletion is the best refactor"] --> S5["Review diff for accidental behaviour chang"] --> S6["Stop when the next feature is easier"] --> S7["perfection is not the goal"]
```

Read it top to bottom. Each box in refactor safe must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are cleaning legacy areas, preparing features, or when AI rewrites large code unsupervised. A careful run:

1. Tests or characterisation checks before touching..
2. Small steps, each committed green..
3. Never refactor and feature in one change..
4. Rename and extract before rewriting..
5. Deletion is the best refactor..
6. Review diff for accidental behaviour changes line by line..
7. Stop when the next feature is easier..
8. Perfection is not the goal..

The output is the refactor-safe result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: big-bang rewrites fail quietly for months.
- Ignoring this rule: no tests means refactor is gambling.
- Ignoring this rule: teach the reflex: tests first, small steps, behaviour proven.

## Finish checklist

- [ ] Tests or characterisation checks before touching
- [ ] Small steps, each committed green
- [ ] Never refactor and feature in one change
- [ ] Rename and extract before rewriting
- [ ] Deletion is the best refactor
- [ ] Review diff for accidental behaviour changes line by line
- [ ] Stop when the next feature is easier
- [ ] Perfection is not the goal
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 8. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Checklist items to pass: 11. Description length: 388 characters, written to trigger this skill and not its neighbours.

Plain rule for refactor safe: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Refactor code without breaking behaviour.

Start here: Tests or characterisation checks before touching.

You need before starting: the actual refactor safe request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the refactor safe work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Tests or characterisation checks before touching | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: perfection is not the goal | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (tests or characterisation checks before touching.) because the output already looks finished.
- Rushing past step 2 (small steps, each committed green.) because the output already looks finished.
- Rushing past step 3 (never refactor and feature in one change.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For refactor-safe, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (tests or characterisation checks before touching), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches refactor safe and anyone else sees the result, no. For a private draft nobody will act on, do step one (tests or characterisation checks before touching) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For refactor-safe, the risky gap is usually: big-bang rewrites fail quietly for months.

**How do I know it worked?** The last step is done and evidenced: perfection is not the goal. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use refactor-safe when the request sounds like: "AI rewrites large code unsupervised", "help me with refactor safe", or any task where skipping tests or characterisation checks before touching would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For refactor-safe, the evidence must cover the final step: perfection is not the goal.

## Before and after

Before: tests or characterisation checks before touching skipped, output looks finished, mistakes surface late.
After refactor-safe: perfection is not the goal is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair refactor-safe with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
