---
name: architecture
description: Design software architecture that stays changeable. Use when starting systems, splitting services, choosing patterns or untangling coupled code. Covers: boundaries around business capabilities, not technical layers alone; dependencies point one way; cycles are future incidents; start modular monolith. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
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

Use architecture when when starting systems, splitting services, choosing patterns or untangling coupled code. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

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
