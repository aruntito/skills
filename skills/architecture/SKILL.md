---
name: architecture
description: "Design software architecture that stays changeable. Use when starting systems, splitting services, choosing patterns or untangling coupled code. Covers boundaries around business capabilities, not technical layers alone; dependencies point one way; cycles are future incidents; start modular monolith. For anyone doing architecture with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "2.1.0"
---

# Code Architecture

Architecture is decisions that are expensive to reverse. Spend thought there, speed elsewhere.

## The method

1. Boundaries around business capabilities, not technical layers alone.
2. Dependencies point one way.
3. Cycles are future incidents.
4. Start modular monolith.
5. Split services when scale or teams force it.
6. Interfaces small and explicit.
7. Data ownership per module.
8. Record architecture decisions with alternatives and revisit triggers.

## Rules

- Microservices for a team of one is distributed self-harm.
- Patterns serve problems, not resumes.
- Teach the reflex: boundaries, one-way deps, decisions recorded.

## Life reflex

Boundaries clear, dependencies one way, shared layer fixes. Simple until scale proves need, decisions recorded with trade-offs.

## When to use this

Use architecture when starting systems, splitting services, choosing patterns or untangling coupled code. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Design software architecture that stays changeable.

**Why:** Architecture is decisions that are expensive to reverse. Spend thought there, speed elsewhere. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when starting systems, splitting services, choosing patterns or untangling coupled code, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 8 method steps below in order, starting with: Boundaries around business capabilities, not technical layers alone. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when starting systems, splitting services, choosing patterns or untangling coupled code. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** In the module boundaries visible in the repo, the direction dependencies actually point, who owns which data, and the decision records that name the alternatives and the trigger for revisiting them. Months later, when a change touches five places or an incident crosses services, that is where the architecture gets judged for real.

**Why yes:** Because microservices for a team of one is distributed self-harm, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A small script or a prototype you expect to throw away does not need formal boundaries or decision records. Skipping the thinking when splitting services, sharing data between modules or adding a second team is different: those choices are expensive to reverse, and coupling you accept casually becomes the incident you debug later.

## Diagram

```mermaid
flowchart TD
    S0["Boundaries around business capabilities no"] --> S1["Dependencies point one way"] --> S2["cycles are future incidents"] --> S3["Start modular monolith"] --> S4["split services when scale or teams force i"] --> S5["Interfaces small and explicit"] --> S6["data ownership per module"] --> S7["Record architecture decisions with alterna"]
```

Read it top to bottom. Each box in architecture must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are starting systems, splitting services, choosing patterns or untangling coupled code. A careful run:

1. Boundaries around business capabilities, not technical layers alone..
2. Dependencies point one way..
3. Cycles are future incidents..
4. Start modular monolith..
5. Split services when scale or teams force it..
6. Interfaces small and explicit..
7. Data ownership per module..
8. Record architecture decisions with alternatives and revisit triggers..

The output is the architecture result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: microservices for a team of one is distributed self-harm.
- Ignoring this rule: patterns serve problems, not resumes.
- Ignoring this rule: teach the reflex: boundaries, one-way deps, decisions recorded.

## Finish checklist

- [ ] Boundaries around business capabilities, not technical layers alone
- [ ] Dependencies point one way
- [ ] Cycles are future incidents
- [ ] Start modular monolith
- [ ] Split services when scale or teams force it
- [ ] Interfaces small and explicit
- [ ] Data ownership per module
- [ ] Record architecture decisions with alternatives and revisit triggers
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

Checklist items to pass: 11. Description length: 379 characters, written to trigger this skill and not its neighbours.

Plain rule for architecture: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Design software architecture that stays changeable.

Start here: Boundaries around business capabilities, not technical layers alone.

You need before starting: the actual architecture request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the architecture work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Boundaries around business capabilities, not technical layers alone | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Record architecture decisions with alternatives and revisit triggers | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (boundaries around business capabilities, not technical layers alone.) because the output already looks finished.
- Rushing past step 2 (dependencies point one way.) because the output already looks finished.
- Rushing past step 3 (cycles are future incidents.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For architecture, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (boundaries around business capabilities, not technical layers alone), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches architecture and anyone else sees the result, no. For a private draft nobody will act on, do step one (boundaries around business capabilities, not technical layers alone) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For architecture, the risky gap is usually: microservices for a team of one is distributed self-harm.

**How do I know it worked?** The last step is done and evidenced: record architecture decisions with alternatives and revisit triggers. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use architecture when the request sounds like: "this work comes up", "help me with architecture", or any task where skipping boundaries around business capabilities, not technical layers alone would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For architecture, the evidence must cover the final step: record architecture decisions with alternatives and revisit triggers.

## Before and after

Before: boundaries around business capabilities, not technical layers alone skipped, output looks finished, mistakes surface late.
After architecture: record architecture decisions with alternatives and revisit triggers is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair architecture with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
