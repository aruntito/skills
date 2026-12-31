---
name: realtime
description: "Build realtime features like chat, presence and live updates reliably. Use when adding websockets, live feeds, collaboration or notifications. Covers design for disconnects; server is source of truth; client optimism reconciles visibly; presence and typing are best-effort, never block core flows. For anyone doing realtime with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "2.0.0"
---

# Realtime Features

Realtime is distributed systems wearing a friendly UI.

## The method

1. Design for disconnects: reconnect, resync, missed-message catch-up.
2. Server is source of truth.
3. Client optimism reconciles visibly.
4. Presence and typing are best-effort, never block core flows.
5. Rate limit and authorise every channel subscription.
6. Load test connection counts before launch day.

## Rules

- Polling is fine until it is not.
- Measure first.
- Ordering and duplicates handled explicitly.
- Teach the reflex: disconnect designed, server truth, channels authorised.

## Ops reflex

Realtime only where it earns complexity. Reconnect, ordering and presence handled, fallback to polling, load tested before launch.

## When to use this

Use realtime when adding websockets, live feeds, collaboration or notifications. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Build realtime features like chat, presence and live updates reliably.

**Why:** Realtime is distributed systems wearing a friendly UI. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when adding websockets, live feeds, collaboration or notifications, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: Design for disconnects: reconnect, resync, missed-message catch-up. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when adding websockets, live feeds, collaboration or notifications. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** In two browser windows on a flaky connection, in the reconnect and resync behaviour, and in server logs showing missed messages being caught up. Presence and typing indicators count as decoration there; authorised channels and load test results are the real evidence.

**Why yes:** Because polling is fine until it is not, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A dashboard that refreshes every minute can poll and skip sockets entirely. For chat, collaboration, or live notifications, skipping disconnect handling and per-channel authorisation leaves users with silent gaps and data they should never have seen.

## Diagram

```mermaid
flowchart TD
    S0["Design for disconnects"] --> S1["Server is source of truth"] --> S2["client optimism reconciles visibly"] --> S3["Presence and typing are besteffort never b"] --> S4["Rate limit and authorise every channel sub"] --> S5["Load test connection counts before launch"]
```

Read it top to bottom. Each box in realtime must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are adding websockets, live feeds, collaboration or notifications. A careful run:

1. Design for disconnects: reconnect, resync, missed-message catch-up..
2. Server is source of truth..
3. Client optimism reconciles visibly..
4. Presence and typing are best-effort, never block core flows..
5. Rate limit and authorise every channel subscription..
6. Load test connection counts before launch day..

The output is the realtime result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: polling is fine until it is not.
- Ignoring this rule: measure first.
- Ignoring this rule: ordering and duplicates handled explicitly.
- Ignoring this rule: teach the reflex: disconnect designed, server truth, channels authorised.

## Finish checklist

- [ ] Design for disconnects: reconnect, resync, missed-message catch-up
- [ ] Server is source of truth
- [ ] Client optimism reconciles visibly
- [ ] Presence and typing are best-effort, never block core flows
- [ ] Rate limit and authorise every channel subscription
- [ ] Load test connection counts before launch day
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 6. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Checklist items to pass: 9. Description length: 371 characters, written to trigger this skill and not its neighbours.

Plain rule for realtime: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Build realtime features like chat, presence and live updates reliably.

Start here: Design for disconnects: reconnect, resync, missed-message catch-up.

You need before starting: the actual realtime request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the realtime work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Design for disconnects: reconnect, resync, missed-message catch-up | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Load test connection counts before launch day | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (design for disconnects: reconnect, resync, missed-message catch-up.) because the output already looks finished.
- Rushing past step 2 (server is source of truth.) because the output already looks finished.
- Rushing past step 3 (client optimism reconciles visibly.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For realtime, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (design for disconnects: reconnect, resync, missed-message catch-up), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches realtime and anyone else sees the result, no. For a private draft nobody will act on, do step one (design for disconnects: reconnect, resync, missed-message catch-up) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For realtime, the risky gap is usually: polling is fine until it is not.

**How do I know it worked?** The last step is done and evidenced: load test connection counts before launch day. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use realtime when the request sounds like: "this work comes up", "help me with realtime", or any task where skipping design for disconnects: reconnect, resync, missed-message catch-up would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For realtime, the evidence must cover the final step: load test connection counts before launch day.

## Before and after

Before: design for disconnects: reconnect, resync, missed-message catch-up skipped, output looks finished, mistakes surface late.
After realtime: load test connection counts before launch day is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair realtime with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
