---
name: realtime
description: Build realtime features like chat, presence and live updates reliably. Use when adding websockets, live feeds, collaboration or notifications. Covers: design for disconnects; server is source of truth; client optimism reconciles visibly; presence and typing are best-effort, never block core flows. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Realtime Features

Realtime is distributed systems wearing a friendly UI.

## The method

1. Design for disconnects: reconnect, resync, missed-message catch-up.
2. Server is source of truth.
3. client optimism reconciles visibly.
4. Presence and typing are best-effort, never block core flows.
5. Rate limit and authorise every channel subscription.
6. Load test connection counts before launch day.

## Rules

- Polling is fine until it is not.
- measure first.
- Ordering and duplicates handled explicitly.
- Teach the reflex: disconnect designed, server truth, channels authorised.

## When to use this

Use realtime when when adding websockets, live feeds, collaboration or notifications. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Design for disconnects"] --> S1["Server is source of truth"] --> S2["client optimism reconciles visibly"] --> S3["Presence and typing are besteffort never b"] --> S4["Rate limit and authorise every channel sub"] --> S5["Load test connection counts before launch"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Design for disconnects: reconnect, resync, missed-message catch-up.
2. Server is source of truth.
3. client optimism reconciles visibly.
4. Presence and typing are best-effort, never block core flows.
5. Rate limit and authorise every channel subscription.
6. Load test connection counts before launch day.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Polling is fine until it is not.
- measure first.
- Ordering and duplicates handled explicitly.
- Teach the reflex: disconnect designed, server truth, channels authorised.

## Finish checklist

- [ ] Design for disconnects
- [ ] Server is source of truth
- [ ] client optimism reconciles visibly
- [ ] Presence and typing are besteffort never b
- [ ] Rate limit and authorise every channel sub
- [ ] Load test connection counts before launch
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
