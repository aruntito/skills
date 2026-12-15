---
name: refactor-safe
description: Refactor code without breaking behaviour. Use when cleaning legacy areas, preparing features, or when AI rewrites large code unsupervised. Covers: tests or characterisation checks before touching; small steps, each committed green; never refactor and feature in one change; rename and extract before rewriting. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Refactoring Safe

Refactoring changes structure, not behaviour. Prove behaviour stayed.

## The method

1. Tests or characterisation checks before touching.
2. Small steps, each committed green.
3. never refactor and feature in one change.
4. Rename and extract before rewriting.
5. deletion is the best refactor.
6. Review diff for accidental behaviour changes line by line.
7. Stop when the next feature is easier.
8. perfection is not the goal.

## Rules

- Big-bang rewrites fail quietly for months.
- No tests means refactor is gambling.
- Teach the reflex: tests first, small steps, behaviour proven.

## When to use this

Use refactor-safe when when cleaning legacy areas, preparing features, or when AI rewrites large code unsupervised. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Tests or characterisation checks before to"] --> S1["Small steps each committed green"] --> S2["never refactor and feature in one change"] --> S3["Rename and extract before rewriting"] --> S4["deletion is the best refactor"] --> S5["Review diff for accidental behaviour chang"] --> S6["Stop when the next feature is easier"] --> S7["perfection is not the goal"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Tests or characterisation checks before touching.
2. Small steps, each committed green.
3. never refactor and feature in one change.
4. Rename and extract before rewriting.
5. deletion is the best refactor.
6. Review diff for accidental behaviour changes line by line.
7. Stop when the next feature is easier.
8. perfection is not the goal.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Big-bang rewrites fail quietly for months.
- No tests means refactor is gambling.
- Teach the reflex: tests first, small steps, behaviour proven.

## Finish checklist

- [ ] Tests or characterisation checks before to
- [ ] Small steps each committed green
- [ ] never refactor and feature in one change
- [ ] Rename and extract before rewriting
- [ ] deletion is the best refactor
- [ ] Review diff for accidental behaviour chang
- [ ] Stop when the next feature is easier
- [ ] perfection is not the goal
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
