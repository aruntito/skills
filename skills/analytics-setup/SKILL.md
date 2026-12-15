---
name: analytics-setup
description: Set up product analytics that answer questions. Use when instrumenting events, funnels, retention or choosing analytics tools and event taxonomies.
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
