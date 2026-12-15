---
name: mobile-basics
description: Build mobile apps that feel native and survive real devices. Use when starting iOS/Android or cross-platform apps, or fixing jank, crashes and store rejection risks. Covers: test on mid-range Android and older iPhone, not only flagship; offline first for core flows; sync conflicts resolved visibly, never silently; respect platform patterns for navigation, gestures and permissions. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Mobile App Basics

Phones are slow, networks lie, screens vary. Design for the worst device your users own.

## The method

1. Test on mid-range Android and older iPhone, not only flagship simulators.
2. Offline first for core flows.
3. sync conflicts resolved visibly, never silently.
4. Respect platform patterns for navigation, gestures and permissions.
5. ask permission in context.
6. Crash reporting and staged rollout from v1.
7. battery and data use measured.

## Rules

- App size and startup time are features.
- Review guidelines read before building, not before submitting.
- Teach the reflex: worst device, offline core, staged rollout.

## When to use this

Use mobile-basics when when starting iOS/Android or cross-platform apps, or fixing jank, crashes and store rejection risks. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Test on midrange Android and older iPhone"] --> S1["Offline first for core flows"] --> S2["sync conflicts resolved visibly never sile"] --> S3["Respect platform patterns for navigation g"] --> S4["ask permission in context"] --> S5["Crash reporting and staged rollout from v1"] --> S6["battery and data use measured"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Test on mid-range Android and older iPhone, not only flagship simulators.
2. Offline first for core flows.
3. sync conflicts resolved visibly, never silently.
4. Respect platform patterns for navigation, gestures and permissions.
5. ask permission in context.
6. Crash reporting and staged rollout from v1.
7. battery and data use measured.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- App size and startup time are features.
- Review guidelines read before building, not before submitting.
- Teach the reflex: worst device, offline core, staged rollout.

## Finish checklist

- [ ] Test on midrange Android and older iPhone
- [ ] Offline first for core flows
- [ ] sync conflicts resolved visibly never sile
- [ ] Respect platform patterns for navigation g
- [ ] ask permission in context
- [ ] Crash reporting and staged rollout from v1
- [ ] battery and data use measured
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
