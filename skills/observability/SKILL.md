---
name: observability
description: "Add logging, metrics and alerts so production tells you the truth. Use when launching, debugging blind, setting alerts, or after an incident nobody saw coming. Covers structured logs with request IDs; golden signals; alerts on user impact, not noise; dashboards answer. For anyone doing observability with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.9.0"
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

## Growth reflex

Logs, metrics and traces that answer what broke, for whom, since when. Alert on user impact, not noise, dashboards people actually open.

## When to use this

Use observability when launching, debugging blind, setting alerts, or after an incident nobody saw coming. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Add logging, metrics and alerts so production tells you the truth.

**Why:** You cannot fix what you cannot see. Production without observability is guessing with users. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when launching, debugging blind, setting alerts, or after an incident nobody saw coming, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: Structured logs with request IDs; never log secrets or personal data. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when launching, debugging blind, setting alerts, or after an incident nobody saw coming. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** In production logs tied to a request ID, on dashboards for latency and errors per key flow, and in the alert that wakes someone at 3 a.m. If those surfaces cannot say who is affected and what changed, the system is not observable yet.

**Why yes:** Because an alert without a runbook is just anxiety delivered faster, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A local script or a short-lived internal tool can live on print statements and manual checks. Launching a user-facing service without golden signals and owned alerts is false economy, because the first incident will be debugged by guessing while users report it for you.

## Diagram

```mermaid
flowchart TD
    S0["Structured logs with request IDs"] --> S1["Golden signals"] --> S2["Alerts on user impact not noise"] --> S3["Dashboards answer"] --> S4["Track deploys on graphs"] --> S5["Review alerts monthly"]
```

Read it top to bottom. Each box in observability must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are launching, debugging blind, setting alerts, or after an incident nobody saw coming. A careful run:

1. Structured logs with request IDs; never log secrets or personal data..
2. Golden signals: latency, traffic, errors, saturation, per key flow..
3. Alerts on user impact, not noise; every alert has an owner and a runbook..
4. Dashboards answer: is it broken, for whom, since when, what changed..
5. Track deploys on graphs; most incidents start at a change..
6. Review alerts monthly; delete the ones nobody acts on..

The output is the observability result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: an alert without a runbook is just anxiety delivered faster.
- Ignoring this rule: logs you never read are storage bills, not observability.
- Ignoring this rule: teach the reflex: golden signals, impact alerts, runbooks.

## Finish checklist

- [ ] Structured logs with request IDs; never log secrets or personal data
- [ ] Golden signals: latency, traffic, errors, saturation, per key flow
- [ ] Alerts on user impact, not noise; every alert has an owner and a runbook
- [ ] Dashboards answer: is it broken, for whom, since when, what changed
- [ ] Track deploys on graphs; most incidents start at a change
- [ ] Review alerts monthly; delete the ones nobody acts on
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

Checklist items to pass: 9. Description length: 348 characters, written to trigger this skill and not its neighbours.

Plain rule for observability: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Add logging, metrics and alerts so production tells you the truth.

Start here: Structured logs with request IDs; never log secrets or personal data.

You need before starting: the actual observability request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the observability work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Structured logs with request IDs; never log secrets or personal data | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Review alerts monthly; delete the ones nobody acts on | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (structured logs with request IDs; never log secrets or personal data.) because the output already looks finished.
- Rushing past step 2 (golden signals: latency, traffic, errors, saturation, per key flow.) because the output already looks finished.
- Rushing past step 3 (alerts on user impact, not noise; every alert has an owner and a runbook.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For observability, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (structured logs with request IDs; never log secrets or personal data), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches observability and anyone else sees the result, no. For a private draft nobody will act on, do step one (structured logs with request IDs; never log secrets or personal data) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For observability, the risky gap is usually: an alert without a runbook is just anxiety delivered faster.

**How do I know it worked?** The last step is done and evidenced: review alerts monthly; delete the ones nobody acts on. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use observability when the request sounds like: "this work comes up", "help me with observability", or any task where skipping structured logs with request IDs; never log secrets or personal data would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For observability, the evidence must cover the final step: review alerts monthly; delete the ones nobody acts on.

## Before and after

Before: structured logs with request IDs; never log secrets or personal data skipped, output looks finished, mistakes surface late.
After observability: review alerts monthly; delete the ones nobody acts on is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair observability with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
