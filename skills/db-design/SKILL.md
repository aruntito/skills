---
name: db-design
description: "Design database schemas that stay correct as data grows. Use when modelling tables, relations, indexes, migrations or fixing slow and inconsistent data. Covers model entities and relations from real questions the app must answer; constraints in the database, not only app code; index for actual query patterns; migrations reversible, backfills batched, never lock big tables. For anyone doing db design with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.9.0"
---

# Database Design

Schemas are promises. Every shortcut becomes a migration someone fears.

## The method

1. Model entities and relations from real questions the app must answer.
2. Constraints in the database, not only app code: unique, foreign keys, checks.
3. Index for actual query patterns; measure before and after.
4. Migrations reversible, backfills batched, never lock big tables blindly.
5. Money and time in exact types; timezones stored in UTC, shown local.
6. Soft delete only with a reason; deleted data still leaks and confuses.

## Rules

- JSON blobs for everything is schema design postponed with interest.
- The database is the last line of correctness; let it enforce.
- Teach the reflex: model questions, constrain, index measured.

## Growth reflex

Model real entities and constraints first. Normalise until it hurts, index for real queries, migrations reversible and tested.

## When to use this

Use db-design when modelling tables, relations, indexes, migrations or fixing slow and inconsistent data. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Design database schemas that stay correct as data grows.

**Why:** Schemas are promises. Every shortcut becomes a migration someone fears. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when modelling tables, relations, indexes, migrations or fixing slow and inconsistent data, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: Model entities and relations from real questions the app must answer. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when modelling tables, relations, indexes, migrations or fixing slow and inconsistent data. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** The schema, constraints, indexes and migration files are the surface, tested against the real questions the app must answer in production data. Proof lives in query plans measured before and after, reversible migrations with batched backfills, and money and time stored in exact types with timezones in UTC.

**Why yes:** Because jSON blobs for everything is schema design postponed with interest, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A throwaway prototype or local script with disposable data can use a loose table or a JSON blob and move on. Once real users, money or history depend on the data, skipping constraints and measured indexes is dangerous, because every shortcut returns later as a migration someone fears and data nobody can trust.

## Diagram

```mermaid
flowchart TD
    S0["Model entities and relations from real que"] --> S1["Constraints in the database not only app c"] --> S2["Index for actual query patterns"] --> S3["Migrations reversible backfills batched ne"] --> S4["Money and time in exact types"] --> S5["Soft delete only with a reason"]
```

Read it top to bottom. Each box in db design must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are modelling tables, relations, indexes, migrations or fixing slow and inconsistent data. A careful run:

1. Model entities and relations from real questions the app must answer..
2. Constraints in the database, not only app code: unique, foreign keys, checks..
3. Index for actual query patterns; measure before and after..
4. Migrations reversible, backfills batched, never lock big tables blindly..
5. Money and time in exact types; timezones stored in UTC, shown local..
6. Soft delete only with a reason; deleted data still leaks and confuses..

The output is the db-design result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: jSON blobs for everything is schema design postponed with interest.
- Ignoring this rule: the database is the last line of correctness; let it enforce.
- Ignoring this rule: teach the reflex: model questions, constrain, index measured.

## Finish checklist

- [ ] Model entities and relations from real questions the app must answer
- [ ] Constraints in the database, not only app code: unique, foreign keys, checks
- [ ] Index for actual query patterns; measure before and after
- [ ] Migrations reversible, backfills batched, never lock big tables blindly
- [ ] Money and time in exact types; timezones stored in UTC, shown local
- [ ] Soft delete only with a reason; deleted data still leaks and confuses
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

Checklist items to pass: 9. Description length: 450 characters, written to trigger this skill and not its neighbours.

Plain rule for db design: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Design database schemas that stay correct as data grows.

Start here: Model entities and relations from real questions the app must answer.

You need before starting: the actual db design request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the db design work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Model entities and relations from real questions the app must answer | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Soft delete only with a reason; deleted data still leaks and confuses | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (model entities and relations from real questions the app must answer.) because the output already looks finished.
- Rushing past step 2 (constraints in the database, not only app code: unique, foreign keys, checks.) because the output already looks finished.
- Rushing past step 3 (index for actual query patterns; measure before and after.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For db-design, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (model entities and relations from real questions the app must answer), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches db design and anyone else sees the result, no. For a private draft nobody will act on, do step one (model entities and relations from real questions the app must answer) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For db-design, the risky gap is usually: jSON blobs for everything is schema design postponed with interest.

**How do I know it worked?** The last step is done and evidenced: soft delete only with a reason; deleted data still leaks and confuses. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use db-design when the request sounds like: "this work comes up", "help me with db design", or any task where skipping model entities and relations from real questions the app must answer would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For db-design, the evidence must cover the final step: soft delete only with a reason; deleted data still leaks and confuses.

## Before and after

Before: model entities and relations from real questions the app must answer skipped, output looks finished, mistakes surface late.
After db-design: soft delete only with a reason; deleted data still leaks and confuses is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair db-design with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
