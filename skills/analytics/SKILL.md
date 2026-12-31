---
name: analytics
description: "Set up product analytics that answer questions. Use when instrumenting events, funnels, retention or choosing analytics tools and event taxonomies. Covers define events from decisions; naming convention documented; properties consistent across platforms; verify events in debug view before shipping. For anyone doing analytics with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "2.0.0"
---

# Analytics Setup

Events without a question are noise with storage costs.

## The method

1. Define events from decisions: activation, conversion, retention, revenue.
2. Naming convention documented.
3. Properties consistent across platforms.
4. Verify events in debug view before shipping.
5. Broken tracking lies quietly.
6. Privacy: consent, minimisation, no sensitive data in properties.
7. Dashboards reviewed weekly or deleted.

## Rules

- Track fewer, better events.
- If nobody acts on a metric, stop collecting it.
- Teach the reflex: decision-first events, verified, private.

## Ops reflex

Track events that answer decisions, consent respected, definitions documented. Dashboards checked against raw data, vanity labelled.

## When to use this

Use analytics when instrumenting events, funnels, retention or choosing analytics tools and event taxonomies. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Set up product analytics that answer questions.

**Why:** Events without a question are noise with storage costs. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when instrumenting events, funnels, retention or choosing analytics tools and event taxonomies, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 7 method steps below in order, starting with: Define events from decisions: activation, conversion, retention, revenue. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when instrumenting events, funnels, retention or choosing analytics tools and event taxonomies. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** In the event taxonomy document, the debug view where events are verified before shipping, and the dashboards someone actually reviews each week. Consent settings and the property list matter just as much, because that is where sensitive data either stays out or quietly leaks into storage.

**Why yes:** Because track fewer, better events, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** Pulling a one-off count from tracking that already exists and is trusted needs no new instrumentation plan. Adding funnel, retention or revenue events without defining them from a decision, verifying them, or checking privacy is how teams end up storing noise, breaking trust, and arguing over numbers that were never measuring the same thing.

## Diagram

```mermaid
flowchart TD
    S0["Define events from decisions"] --> S1["Naming convention documented"] --> S2["properties consistent across platforms"] --> S3["Verify events in debug view before shippin"] --> S4["broken tracking lies quietly"] --> S5["Privacy"] --> S6["Dashboards reviewed weekly or deleted"]
```

Read it top to bottom. Each box in analytics must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are instrumenting events, funnels, retention or choosing analytics tools and event taxonomies. A careful run:

1. Define events from decisions: activation, conversion, retention, revenue..
2. Naming convention documented..
3. Properties consistent across platforms..
4. Verify events in debug view before shipping..
5. Broken tracking lies quietly..
6. Privacy: consent, minimisation, no sensitive data in properties..
7. Dashboards reviewed weekly or deleted..

The output is the analytics result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: track fewer, better events.
- Ignoring this rule: if nobody acts on a metric, stop collecting it.
- Ignoring this rule: teach the reflex: decision-first events, verified, private.

## Finish checklist

- [ ] Define events from decisions: activation, conversion, retention, revenue
- [ ] Naming convention documented
- [ ] Properties consistent across platforms
- [ ] Verify events in debug view before shipping
- [ ] Broken tracking lies quietly
- [ ] Privacy: consent, minimisation, no sensitive data in properties
- [ ] Dashboards reviewed weekly or deleted
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 7. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Checklist items to pass: 10. Description length: 374 characters, written to trigger this skill and not its neighbours.

Plain rule for analytics: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Set up product analytics that answer questions.

Start here: Define events from decisions: activation, conversion, retention, revenue.

You need before starting: the actual analytics request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the analytics work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Define events from decisions: activation, conversion, retention, revenue | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Dashboards reviewed weekly or deleted | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (define events from decisions: activation, conversion, retention, revenue.) because the output already looks finished.
- Rushing past step 2 (naming convention documented.) because the output already looks finished.
- Rushing past step 3 (properties consistent across platforms.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For analytics, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (define events from decisions: activation, conversion, retention, revenue), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches analytics and anyone else sees the result, no. For a private draft nobody will act on, do step one (define events from decisions: activation, conversion, retention, revenue) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For analytics, the risky gap is usually: track fewer, better events.

**How do I know it worked?** The last step is done and evidenced: dashboards reviewed weekly or deleted. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use analytics when the request sounds like: "this work comes up", "help me with analytics", or any task where skipping define events from decisions: activation, conversion, retention, revenue would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For analytics, the evidence must cover the final step: dashboards reviewed weekly or deleted.

## Before and after

Before: define events from decisions: activation, conversion, retention, revenue skipped, output looks finished, mistakes surface late.
After analytics: dashboards reviewed weekly or deleted is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair analytics with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
