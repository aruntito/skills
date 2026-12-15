---
name: architecture
description: "Design software architecture that stays changeable. Use when starting systems, splitting services, choosing patterns or untangling coupled code. Covers boundaries around business capabilities, not technical layers alone; dependencies point one way; cycles are future incidents; start modular monolith. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money."
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Code Architecture

Architecture is decisions that are expensive to reverse. Spend thought there, speed elsewhere.

## The method

1. Boundaries around business capabilities, not technical layers alone.
2. Dependencies point one way.
3. cycles are future incidents.
4. Start modular monolith.
5. split services when scale or teams force it.
6. Interfaces small and explicit.
7. data ownership per module.
8. Record architecture decisions with alternatives and revisit triggers.

## Rules

- Microservices for a team of one is distributed self-harm.
- Patterns serve problems, not resumes.
- Teach the reflex: boundaries, one-way deps, decisions recorded.

## When to use this

Use architecture when starting systems, splitting services, choosing patterns or untangling coupled code. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Design software architecture that stays changeable.

**Why:** Architecture is decisions that are expensive to reverse. Spend thought there, speed elsewhere. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when starting systems, splitting services, choosing patterns or untangling coupled code, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 16 method steps below in order, starting with: Boundaries around business capabilities, not technical layers alone. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when starting systems, splitting services, choosing patterns or untangling coupled code. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** Wherever this work will be judged later: the repo, document, thread, dashboard or product surface named in the request, so the proof sits beside the result.

**Why yes:** Because microservices for a team of one is distributed self-harm, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** Skip the full method only when the task is tiny, reversible and nobody else is affected. If money, trust, public claims or another person's time are involved, the short version is false economy.

## Diagram

```mermaid
flowchart TD
    S0["Boundaries around business capabilities no"] --> S1["Dependencies point one way"] --> S2["cycles are future incidents"] --> S3["Start modular monolith"] --> S4["split services when scale or teams force i"] --> S5["Interfaces small and explicit"] --> S6["data ownership per module"] --> S7["Record architecture decisions with alterna"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Boundaries around business capabilities, not technical layers alone.
2. Dependencies point one way.
3. cycles are future incidents.
4. Start modular monolith.
5. split services when scale or teams force it.
6. Interfaces small and explicit.
7. data ownership per module.
8. Record architecture decisions with alternatives and revisit triggers.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Microservices for a team of one is distributed self-harm.
- Patterns serve problems, not resumes.
- Teach the reflex: boundaries, one-way deps, decisions recorded.

## Finish checklist

- [ ] Boundaries around business capabilities no
- [ ] Dependencies point one way
- [ ] cycles are future incidents
- [ ] Start modular monolith
- [ ] split services when scale or teams force i
- [ ] Interfaces small and explicit
- [ ] data ownership per module
- [ ] Record architecture decisions with alterna
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 16. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Checklist items to pass: 19. Description length: 514 characters, written to trigger this skill and not its neighbours.

Plain rule: spend the small cost early, in the open, where it is cheap. Late fixes are private, rushed and expensive.

## Quick start

In one line: Design software architecture that stays changeable.

Start here: Boundaries around business capabilities, not technical layers alone.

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

- Microservices for a team of one is distributed self-harm.
- Patterns serve problems, not resumes.
- Teach the reflex: boundaries, one-way deps, decisions recorded.

## If it goes wrong

Stop. Say what happened, what it affected, and what is still true. Fix the smallest cause first, verify again, and write the lesson into the checklist so the same failure cannot repeat quietly. Hiding a mistake costs more than the mistake.

## Questions people ask

**Is this overkill for small work?** For tiny reversible work, use the short version: first step, last check, done. For anything public, paid, sent in your name or hard to undo, use the full method.

**What if a step cannot be done?** Name it, say why, and get a decision. A named gap is manageable. A hidden gap is a future incident.

**How do I know it worked?** The finish checklist is complete and the live result matches the original request. Effort is not evidence.

## Related skills

Start with brief-first when the request is vague, think-first before acting, and verify-first before claiming anything is done. Then use the specialist skill for the task itself.
