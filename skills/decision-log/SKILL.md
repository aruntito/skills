---
name: decision-log
description: Record decisions so teams and AIs stop relitigating them. Use when choices keep reopening, handovers lose context, or architecture and product calls need a trail. Covers: one entry per decision; record what would change the decision; link evidence; keep it where the work lives, searchable, one canonical place. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Decision Log

Undocumented decisions get remade monthly. A log turns arguments into references.

## The method

1. One entry per decision: date, decision, owner, alternatives considered, why.
2. Record what would change the decision; new evidence reopens, opinions do not.
3. Link evidence: data, tests, customer quotes, not just conclusions.
4. Keep it where the work lives, searchable, one canonical place.
5. Mark superseded decisions, never delete them; history prevents repeats.
6. Review quarterly for decisions whose assumptions expired.

## Rules

- We decided that is not a record; the entry is.
- Proposals and decisions live in separate lists, always.
- Teach the reflex: date, owner, alternatives, revisit trigger.

## When to use this

Use decision-log when when choices keep reopening, handovers lose context, or architecture and product calls need a trail. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["One entry per decision"] --> S1["Record what would change the decision"] --> S2["Link evidence"] --> S3["Keep it where the work lives searchable on"] --> S4["Mark superseded decisions never delete the"] --> S5["Review quarterly for decisions whose assum"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. One entry per decision: date, decision, owner, alternatives considered, why.
2. Record what would change the decision; new evidence reopens, opinions do not.
3. Link evidence: data, tests, customer quotes, not just conclusions.
4. Keep it where the work lives, searchable, one canonical place.
5. Mark superseded decisions, never delete them; history prevents repeats.
6. Review quarterly for decisions whose assumptions expired.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- We decided that is not a record; the entry is.
- Proposals and decisions live in separate lists, always.
- Teach the reflex: date, owner, alternatives, revisit trigger.

## Finish checklist

- [ ] One entry per decision
- [ ] Record what would change the decision
- [ ] Link evidence
- [ ] Keep it where the work lives searchable on
- [ ] Mark superseded decisions never delete the
- [ ] Review quarterly for decisions whose assum
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
