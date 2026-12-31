---
name: clean-data
description: "Clean messy data without corrupting it. Use when importing spreadsheets, merging datasets, deduplicating or fixing inconsistent records. Covers keep raw original untouched; clean in copies with scripts, not manual edits; profile first; rules written and repeatable. For anyone doing clean data with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "2.1.0"
---

# Data Cleaning

Cleaning data silently is editing history. Every change needs a trail.

## The method

1. Keep raw original untouched.
2. Clean in copies with scripts, not manual edits.
3. Profile first: missing, duplicates, outliers, format variants counted.
4. Rules written and repeatable.
5. Ambiguous cases flagged, not guessed.
6. Validate totals and samples before and after.
7. Document transformations so anyone can reproduce.

## Rules

- Deleting duplicates without a rule deletes customers.
- Manual spreadsheet fixes do not scale or audit.
- Teach the reflex: raw preserved, rules scripted, validated.

## Life reflex

Profile before cleaning, keep raw untouched, document every transformation. Duplicates, nulls and outliers handled explicitly, reproducible pipeline.

## When to use this

Use clean-data when importing spreadsheets, merging datasets, deduplicating or fixing inconsistent records. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Clean messy data without corrupting it.

**Why:** Cleaning data silently is editing history. Every change needs a trail. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when importing spreadsheets, merging datasets, deduplicating or fixing inconsistent records, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 7 method steps below in order, starting with: Keep raw original untouched. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when importing spreadsheets, merging datasets, deduplicating or fixing inconsistent records. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** Beside the untouched raw original, in the scripted rules that produced the cleaned copy, and in the profile counts for missing values, duplicates, outliers and format variants. Validation totals before and after, plus the flagged ambiguous rows nobody guessed at, are what let another person reproduce the result and trust it.

**Why yes:** Because deleting duplicates without a rule deletes customers, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** Tidying a short personal list by eye, where no decision rides on it, does not need a full pipeline. Merging customer, financial or operational records with silent manual edits is editing history: deleting duplicates without a rule deletes customers, and nobody can audit or repeat what you did.

## Diagram

```mermaid
flowchart TD
    S0["Keep raw original untouched"] --> S1["clean in copies with scripts not manual ed"] --> S2["Profile first"] --> S3["Rules written and repeatable"] --> S4["ambiguous cases flagged not guessed"] --> S5["Validate totals and samples before and aft"] --> S6["Document transformations so anyone can rep"]
```

Read it top to bottom. Each box in clean data must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are importing spreadsheets, merging datasets, deduplicating or fixing inconsistent records. A careful run:

1. Keep raw original untouched..
2. Clean in copies with scripts, not manual edits..
3. Profile first: missing, duplicates, outliers, format variants counted..
4. Rules written and repeatable..
5. Ambiguous cases flagged, not guessed..
6. Validate totals and samples before and after..
7. Document transformations so anyone can reproduce..

The output is the clean-data result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: deleting duplicates without a rule deletes customers.
- Ignoring this rule: manual spreadsheet fixes do not scale or audit.
- Ignoring this rule: teach the reflex: raw preserved, rules scripted, validated.

## Finish checklist

- [ ] Keep raw original untouched
- [ ] Clean in copies with scripts, not manual edits
- [ ] Profile first: missing, duplicates, outliers, format variants counted
- [ ] Rules written and repeatable
- [ ] Ambiguous cases flagged, not guessed
- [ ] Validate totals and samples before and after
- [ ] Document transformations so anyone can reproduce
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

Checklist items to pass: 10. Description length: 341 characters, written to trigger this skill and not its neighbours.

Plain rule for clean data: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Clean messy data without corrupting it.

Start here: Keep raw original untouched.

You need before starting: the actual clean data request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the clean data work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Keep raw original untouched | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Document transformations so anyone can reproduce | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (keep raw original untouched.) because the output already looks finished.
- Rushing past step 2 (clean in copies with scripts, not manual edits.) because the output already looks finished.
- Rushing past step 3 (profile first: missing, duplicates, outliers, format variants counted.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For clean-data, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (keep raw original untouched), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches clean data and anyone else sees the result, no. For a private draft nobody will act on, do step one (keep raw original untouched) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For clean-data, the risky gap is usually: deleting duplicates without a rule deletes customers.

**How do I know it worked?** The last step is done and evidenced: document transformations so anyone can reproduce. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use clean-data when the request sounds like: "this work comes up", "help me with clean data", or any task where skipping keep raw original untouched would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For clean-data, the evidence must cover the final step: document transformations so anyone can reproduce.

## Before and after

Before: keep raw original untouched skipped, output looks finished, mistakes surface late.
After clean-data: document transformations so anyone can reproduce is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair clean-data with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
