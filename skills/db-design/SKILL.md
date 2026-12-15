---
name: db-design
description: Design database schemas that stay correct as data grows. Use when modelling tables, relations, indexes, migrations or fixing slow and inconsistent data. Covers: model entities and relations from real questions the app must answer; constraints in the database, not only app code; index for actual query patterns; migrations reversible, backfills batched, never lock big tables. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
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

## When to use this

Use db-design when when modelling tables, relations, indexes, migrations or fixing slow and inconsistent data. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Design database schemas that stay correct as data grows.

**Why:** Schemas are promises. Every shortcut becomes a migration someone fears. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Founders, builders, creators, freelancers and teams using an AI agent for this work, and the AI itself, which needs explicit guardrails instead of vibes. Beginners get a safe default path; experienced operators get a checklist that catches the step they would have skipped under time pressure.

**How:** Follow the method in order: Model entities and relations from real questions the app must answer; Constraints in the database, not only app code; Index for actual query patterns; measure before and after; Migrations reversible, backfills batched, never lock big tables blindly; Money and time in exact types; timezones stored in UTC, shown local; Soft delete only with a reason; deleted data still leaks and confuses; Model entities and relations from real questions the app must answer; Constraints in the database, not only app code; Index for actual query patterns; measure before and after; Migrations reversible, backfills batched, never lock big tables blindly; Money and time in exact types; timezones stored in UTC, shown local; Soft delete only with a reason; deleted data still leaks and confuses. Each step produces evidence for the next; skipping a step is a decision that must be named, not an accident.

**When:** Use it when when modelling tables, relations, indexes, migrations or fixing slow and inconsistent data. Earlier is cheaper: most corrections in this area cost ten times more after launch, sending, merging or publishing.

**Where:** In the repo, document, thread or product surface where the work actually lives, so the next person or agent finds the evidence in context, not in a chat that scrolls away.

**Why yes:** Because the cost is minutes of structure and the payoff is fewer reworks, fewer broken promises, and results another person can verify without trusting your memory.

**Why not:** Do not apply it mechanically to trivial, reversible, low-stakes tasks where the overhead exceeds the risk, and do not let the checklist replace judgement: if reality contradicts the method, name the contradiction, adapt, and record why.

## Diagram

```mermaid
flowchart TD
    S0["Model entities and relations from real que"] --> S1["Constraints in the database not only app c"] --> S2["Index for actual query patterns"] --> S3["Migrations reversible backfills batched ne"] --> S4["Money and time in exact types"] --> S5["Soft delete only with a reason"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Model entities and relations from real questions the app must answer.
2. Constraints in the database, not only app code: unique, foreign keys, checks.
3. Index for actual query patterns; measure before and after.
4. Migrations reversible, backfills batched, never lock big tables blindly.
5. Money and time in exact types; timezones stored in UTC, shown local.
6. Soft delete only with a reason; deleted data still leaks and confuses.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- JSON blobs for everything is schema design postponed with interest.
- The database is the last line of correctness; let it enforce.
- Teach the reflex: model questions, constrain, index measured.

## Finish checklist

- [ ] Model entities and relations from real que
- [ ] Constraints in the database not only app c
- [ ] Index for actual query patterns
- [ ] Migrations reversible backfills batched ne
- [ ] Money and time in exact types
- [ ] Soft delete only with a reason
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 12. Skipping one is a named decision, not a shortcut.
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

In one line: Design database schemas that stay correct as data grows.

Start here: Model entities and relations from real questions the app must answer.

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

- JSON blobs for everything is schema design postponed with interest.
- The database is the last line of correctness; let it enforce.
- Teach the reflex: model questions, constrain, index measured.

## If it goes wrong

Stop. Say what happened, what it affected, and what is still true. Fix the smallest cause first, verify again, and write the lesson into the checklist so the same failure cannot repeat quietly. Hiding a mistake costs more than the mistake.

## Questions people ask

**Is this overkill for small work?** For tiny reversible work, use the short version: first step, last check, done. For anything public, paid, sent in your name or hard to undo, use the full method.

**What if a step cannot be done?** Name it, say why, and get a decision. A named gap is manageable. A hidden gap is a future incident.

**How do I know it worked?** The finish checklist is complete and the live result matches the original request. Effort is not evidence.

## Related skills

Start with brief-first when the request is vague, think-first before acting, and verify-first before claiming anything is done. Then use the specialist skill for the task itself.
