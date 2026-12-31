---
name: queues-jobs
description: "Design background jobs and queues that do not lose work. Use when adding async processing, emails, webhooks, retries or scheduled tasks. Covers jobs idempotent; retries with backoff and a dead-letter queue someone actually checks; payloads carry IDs, not stale copies of data; timeouts and concurrency limits per job type. For anyone doing queues jobs with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "2.0.0"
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

## Ops reflex

Background jobs idempotent, retry with backoff, dead letter visible. Queue depth alerted, poison jobs isolated, never silent loss.

## When to use this

Use queues-jobs when adding async processing, emails, webhooks, retries or scheduled tasks. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Design background jobs and queues that do not lose work.

**Why:** Async work fails silently unless you design for visibility. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when adding async processing, emails, webhooks, retries or scheduled tasks, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 5 method steps below in order, starting with: Jobs idempotent: running twice causes no double charge or double email. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when adding async processing, emails, webhooks, retries or scheduled tasks. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** In the queue dashboard showing depth, failures, and oldest job age, in the dead-letter queue someone actually opens, and in customer inboxes that must never receive the same email twice. Retry logs with backoff are where silent loss becomes visible.

**Why yes:** Because fire-and-forget is lose-and-apologise, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A one-off script you watch run to completion can skip idempotency keys and dead-letter handling. Background work that charges cards, sends mail, or processes webhooks without those guards will eventually duplicate or drop something, usually during a deploy or an outage.

## Diagram

```mermaid
flowchart TD
    S0["Jobs idempotent"] --> S1["Retries with backoff and a deadletter queu"] --> S2["Payloads carry IDs not stale copies of dat"] --> S3["Timeouts and concurrency limits per job ty"] --> S4["Dashboard"]
```

Read it top to bottom. Each box in queues jobs must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are adding async processing, emails, webhooks, retries or scheduled tasks. A careful run:

1. Jobs idempotent: running twice causes no double charge or double email..
2. Retries with backoff and a dead-letter queue someone actually checks..
3. Payloads carry IDs, not stale copies of data..
4. Timeouts and concurrency limits per job type..
5. Dashboard: queue depth, failures, oldest job age, alerted..

The output is the queues-jobs result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: fire-and-forget is lose-and-apologise.
- Ignoring this rule: every job needs an owner and a failure path.
- Ignoring this rule: teach the reflex: idempotent, retry bounded, dead-letter watched.

## Finish checklist

- [ ] Jobs idempotent: running twice causes no double charge or double email
- [ ] Retries with backoff and a dead-letter queue someone actually checks
- [ ] Payloads carry IDs, not stale copies of data
- [ ] Timeouts and concurrency limits per job type
- [ ] Dashboard: queue depth, failures, oldest job age, alerted
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 5. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Checklist items to pass: 8. Description length: 399 characters, written to trigger this skill and not its neighbours.

Plain rule for queues jobs: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Design background jobs and queues that do not lose work.

Start here: Jobs idempotent: running twice causes no double charge or double email.

You need before starting: the actual queues jobs request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the queues jobs work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Jobs idempotent: running twice causes no double charge or double email | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Dashboard: queue depth, failures, oldest job age, alerted | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (jobs idempotent: running twice causes no double charge or double email.) because the output already looks finished.
- Rushing past step 2 (retries with backoff and a dead-letter queue someone actually checks.) because the output already looks finished.
- Rushing past step 3 (payloads carry IDs, not stale copies of data.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For queues-jobs, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (jobs idempotent: running twice causes no double charge or double email), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches queues jobs and anyone else sees the result, no. For a private draft nobody will act on, do step one (jobs idempotent: running twice causes no double charge or double email) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For queues-jobs, the risky gap is usually: fire-and-forget is lose-and-apologise.

**How do I know it worked?** The last step is done and evidenced: dashboard: queue depth, failures, oldest job age, alerted. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use queues-jobs when the request sounds like: "this work comes up", "help me with queues jobs", or any task where skipping jobs idempotent: running twice causes no double charge or double email would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For queues-jobs, the evidence must cover the final step: dashboard: queue depth, failures, oldest job age, alerted.

## Before and after

Before: jobs idempotent: running twice causes no double charge or double email skipped, output looks finished, mistakes surface late.
After queues-jobs: dashboard: queue depth, failures, oldest job age, alerted is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair queues-jobs with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
