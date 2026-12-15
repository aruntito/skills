---
name: queues-and-jobs
description: Design background jobs and queues that do not lose work. Use when adding async processing, emails, webhooks, retries or scheduled tasks.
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
