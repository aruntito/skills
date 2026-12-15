---
name: risk-list
description: Track project risks before they become incidents. Use when planning launches, migrations, partnerships or anything where one failure can sink the outcome. Covers: list risks as cause, event, impact; score likelihood and impact; for each top risk; review weekly. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Risk Register

Risks written down get managed. Risks in heads get discovered at the worst moment.

## The method

1. List risks as cause, event, impact: if X happens, Y breaks, costing Z.
2. Score likelihood and impact; own the top five with named mitigations.
3. For each top risk: prevention, detection signal, and response if it lands.
4. Review weekly; risks expire, grow and change owners.
5. Include people and vendor risks, not only technical ones.
6. Accept some risks in writing; unowned acceptance is just hope.

## Rules

- A risk with no owner and no signal is a surprise scheduled.
- Mitigation cheaper than the incident is the whole point.
- Teach the reflex: named, scored, owned, signalled.

## When to use this

Use risk-list when when planning launches, migrations, partnerships or anything where one failure can sink the outcome. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["List risks as cause event impact"] --> S1["Score likelihood and impact"] --> S2["For each top risk"] --> S3["Review weekly"] --> S4["Include people and vendor risks not only t"] --> S5["Accept some risks in writing"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. List risks as cause, event, impact: if X happens, Y breaks, costing Z.
2. Score likelihood and impact; own the top five with named mitigations.
3. For each top risk: prevention, detection signal, and response if it lands.
4. Review weekly; risks expire, grow and change owners.
5. Include people and vendor risks, not only technical ones.
6. Accept some risks in writing; unowned acceptance is just hope.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- A risk with no owner and no signal is a surprise scheduled.
- Mitigation cheaper than the incident is the whole point.
- Teach the reflex: named, scored, owned, signalled.

## Finish checklist

- [ ] List risks as cause event impact
- [ ] Score likelihood and impact
- [ ] For each top risk
- [ ] Review weekly
- [ ] Include people and vendor risks not only t
- [ ] Accept some risks in writing
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
