---
name: queues-jobs
description: Design background jobs and queues that do not lose work. Use when adding async processing, emails, webhooks, retries or scheduled tasks. Covers: jobs idempotent; retries with backoff and a dead-letter queue someone actually checks; payloads carry IDs, not stale copies of data; timeouts and concurrency limits per job type. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Queues And Jobs

Async work fails silently unless you design for visibility.

## The method

1. Jobs idempotent: running twice causes no double charge or double email.
2. Retries with backoff and a dead-letter queue someone actually checks.
3. Payloads carry IDs, not stale copies of data.
4. Timeouts and concurrency limits per job type.
5. Dashboard: queue depth, failures, oldest job age, alerted.

## Rules

- Fire-and-forget is lose-and-apologise.
- Every job needs an owner and a failure path.
- Teach the reflex: idempotent, retry bounded, dead-letter watched.

## When to use this

Use queues-jobs when when adding async processing, emails, webhooks, retries or scheduled tasks. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Jobs idempotent"] --> S1["Retries with backoff and a deadletter queu"] --> S2["Payloads carry IDs not stale copies of dat"] --> S3["Timeouts and concurrency limits per job ty"] --> S4["Dashboard"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Jobs idempotent: running twice causes no double charge or double email.
2. Retries with backoff and a dead-letter queue someone actually checks.
3. Payloads carry IDs, not stale copies of data.
4. Timeouts and concurrency limits per job type.
5. Dashboard: queue depth, failures, oldest job age, alerted.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Fire-and-forget is lose-and-apologise.
- Every job needs an owner and a failure path.
- Teach the reflex: idempotent, retry bounded, dead-letter watched.

## Finish checklist

- [ ] Jobs idempotent
- [ ] Retries with backoff and a deadletter queu
- [ ] Payloads carry IDs not stale copies of dat
- [ ] Timeouts and concurrency limits per job ty
- [ ] Dashboard
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
