---
name: incident-ready
description: Respond to security incidents and outages calmly and in order. Use when something is breached, down, leaking or behaving like an attack, or preparing a runbook before it happens. Covers: contain first; preserve evidence; scope honestly; fix the root cause, rotate everything adjacent, verify the hole is. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Incident Response

Incidents punish improvisation. The order is contain, understand, fix, tell, learn.

## The method

1. Contain first: revoke keys, block traffic, take the feature offline if needed. Stop the bleeding before diagnosing.
2. Preserve evidence: logs, timestamps, affected records. Do not wipe the scene.
3. Scope honestly: what data, which users, since when. Unknown means say unknown.
4. Fix the root cause, rotate everything adjacent, verify the hole is closed.
5. Tell affected users plainly and early: what happened, what it means, what you did.
6. Write the postmortem blameless and specific; every lesson becomes a checklist or test.

## Rules

- Speed of honesty beats perfection of statement.
- Never quietly fix a breach that affected users' data.
- Teach the reflex: contain, preserve, scope, fix, tell, learn.

## When to use this

Use incident-ready when when something is breached, down, leaking or behaving like an attack, or preparing a runbook before it happens. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Contain first"] --> S1["Preserve evidence"] --> S2["Scope honestly"] --> S3["Fix the root cause rotate everything adjac"] --> S4["Tell affected users plainly and early"] --> S5["Write the postmortem blameless and specifi"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Contain first: revoke keys, block traffic, take the feature offline if needed. Stop the bleeding before diagnosing.
2. Preserve evidence: logs, timestamps, affected records. Do not wipe the scene.
3. Scope honestly: what data, which users, since when. Unknown means say unknown.
4. Fix the root cause, rotate everything adjacent, verify the hole is closed.
5. Tell affected users plainly and early: what happened, what it means, what you did.
6. Write the postmortem blameless and specific; every lesson becomes a checklist or test.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Speed of honesty beats perfection of statement.
- Never quietly fix a breach that affected users' data.
- Teach the reflex: contain, preserve, scope, fix, tell, learn.

## Finish checklist

- [ ] Contain first
- [ ] Preserve evidence
- [ ] Scope honestly
- [ ] Fix the root cause rotate everything adjac
- [ ] Tell affected users plainly and early
- [ ] Write the postmortem blameless and specifi
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
