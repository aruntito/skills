---
name: observability
description: Add logging, metrics and alerts so production tells you the truth. Use when launching, debugging blind, setting alerts, or after an incident nobody saw coming. Covers: structured logs with request IDs; golden signals; alerts on user impact, not noise; dashboards answer. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Observability Basics

You cannot fix what you cannot see. Production without observability is guessing with users.

## The method

1. Structured logs with request IDs; never log secrets or personal data.
2. Golden signals: latency, traffic, errors, saturation, per key flow.
3. Alerts on user impact, not noise; every alert has an owner and a runbook.
4. Dashboards answer: is it broken, for whom, since when, what changed.
5. Track deploys on graphs; most incidents start at a change.
6. Review alerts monthly; delete the ones nobody acts on.

## Rules

- An alert without a runbook is just anxiety delivered faster.
- Logs you never read are storage bills, not observability.
- Teach the reflex: golden signals, impact alerts, runbooks.
