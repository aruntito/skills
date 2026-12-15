---
name: realtime-features
description: Build realtime features like chat, presence and live updates reliably. Use when adding websockets, live feeds, collaboration or notifications.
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
