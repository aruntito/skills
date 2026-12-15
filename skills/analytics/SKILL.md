---
name: analytics
description: Set up product analytics that answer questions. Use when instrumenting events, funnels, retention or choosing analytics tools and event taxonomies. Covers: define events from decisions; naming convention documented; properties consistent across platforms; verify events in debug view before shipping. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Analytics Setup

Events without a question are noise with storage costs.

## The method

1. Define events from decisions: activation, conversion, retention, revenue.
2. Naming convention documented.
3. properties consistent across platforms.
4. Verify events in debug view before shipping.
5. broken tracking lies quietly.
6. Privacy: consent, minimisation, no sensitive data in properties.
7. Dashboards reviewed weekly or deleted.

## Rules

- Track fewer, better events.
- If nobody acts on a metric, stop collecting it.
- Teach the reflex: decision-first events, verified, private.

## When to use this

Use analytics when when instrumenting events, funnels, retention or choosing analytics tools and event taxonomies. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Define events from decisions"] --> S1["Naming convention documented"] --> S2["properties consistent across platforms"] --> S3["Verify events in debug view before shippin"] --> S4["broken tracking lies quietly"] --> S5["Privacy"] --> S6["Dashboards reviewed weekly or deleted"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Define events from decisions: activation, conversion, retention, revenue.
2. Naming convention documented.
3. properties consistent across platforms.
4. Verify events in debug view before shipping.
5. broken tracking lies quietly.
6. Privacy: consent, minimisation, no sensitive data in properties.
7. Dashboards reviewed weekly or deleted.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Track fewer, better events.
- If nobody acts on a metric, stop collecting it.
- Teach the reflex: decision-first events, verified, private.

## Finish checklist

- [ ] Define events from decisions
- [ ] Naming convention documented
- [ ] properties consistent across platforms
- [ ] Verify events in debug view before shippin
- [ ] broken tracking lies quietly
- [ ] Privacy
- [ ] Dashboards reviewed weekly or deleted
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
