---
name: incident-ready
description: "Respond to security incidents and outages calmly and in order. Use when something is breached, down, leaking or behaving like an attack, or preparing a runbook before it happens. Covers contain first; preserve evidence; scope honestly; fix the root cause, rotate everything adjacent, verify the hole is. For anyone doing incident ready with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.7.0"
---

# Incident Response

Incidents punish improvisation. The order is contain, understand, fix, tell, learn.

## The method

1. Contain first: revoke keys, block traffic, take the feature offline if needed. Stop the bleeding before diagnosing.
2. Preserve evidence: logs, timestamps, affected records. Do not wipe the scene.
3. Scope honestly: what data, which users, since when. Unknown means say unknown.
4. Fix the root cause, rotate everything adjacent, verify the hole is closed.
5. Tell affected users plainly and early: what happened, what it means, what you did.
6. Write the postmortem blameless and specific; every lesson becomes a checklist or test.

## Rules

- Speed of honesty beats perfection of statement.
- Never quietly fix a breach that affected users' data.
- Teach the reflex: contain, preserve, scope, fix, tell, learn.

## Security reflex

Contain first, preserve evidence, scope honestly. Fix the root cause, rotate everything adjacent, verify the hole is closed, then tell and learn.

## When to use this

Use incident-ready when something is breached, down, leaking or behaving like an attack, or preparing a runbook before it happens. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Respond to security incidents and outages calmly and in order.

**Why:** Incidents punish improvisation. The order is contain, understand, fix, tell, learn. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when something is breached, down, leaking or behaving like an attack, or preparing a runbook before it happens, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: Contain first: revoke keys, block traffic, take the feature offline if needed. Stop the bleeding before diagnosing. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when something is breached, down, leaking or behaving like an attack, or preparing a runbook before it happens. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** The record is the incident log with timestamps, preserved logs and affected records, the containment actions such as revoked keys or a feature taken offline, the notice sent to affected users, and the blameless postmortem whose lessons became tests or checklist items. Status pages and support replies are judged against that record.

**Why yes:** Because speed of honesty beats perfection of statement, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A minor internal glitch with no data exposure can be fixed and noted briefly without a full postmortem. Skipping containment, evidence preservation or honest scoping during a breach or outage is dangerous, because diagnosis before containment spreads harm, wiped logs make scope unknowable, and a quiet fix leaves users unprotected.

## Diagram

```mermaid
flowchart TD
    S0["Contain first"] --> S1["Preserve evidence"] --> S2["Scope honestly"] --> S3["Fix the root cause rotate everything adjac"] --> S4["Tell affected users plainly and early"] --> S5["Write the postmortem blameless and specifi"]
```

Read it top to bottom. Each box in incident ready must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are something is breached, down, leaking or behaving like an attack, or preparing a runbook before it happens. A careful run:

1. Contain first: revoke keys, block traffic, take the feature offline if needed. Stop the bleeding before diagnosing..
2. Preserve evidence: logs, timestamps, affected records. Do not wipe the scene..
3. Scope honestly: what data, which users, since when. Unknown means say unknown..
4. Fix the root cause, rotate everything adjacent, verify the hole is closed..
5. Tell affected users plainly and early: what happened, what it means, what you did..
6. Write the postmortem blameless and specific; every lesson becomes a checklist or test..

The output is the incident-ready result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: speed of honesty beats perfection of statement.
- Ignoring this rule: never quietly fix a breach that affected users' data.
- Ignoring this rule: teach the reflex: contain, preserve, scope, fix, tell, learn.

## Finish checklist

- [ ] Contain first: revoke keys, block traffic, take the feature offline if needed. Stop the bleeding before diagnosing
- [ ] Preserve evidence: logs, timestamps, affected records. Do not wipe the scene
- [ ] Scope honestly: what data, which users, since when. Unknown means say unknown
- [ ] Fix the root cause, rotate everything adjacent, verify the hole is closed
- [ ] Tell affected users plainly and early: what happened, what it means, what you did
- [ ] Write the postmortem blameless and specific; every lesson becomes a checklist or test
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

Checklist items to pass: 9. Description length: 383 characters, written to trigger this skill and not its neighbours.

Plain rule for incident ready: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Respond to security incidents and outages calmly and in order.

Start here: Contain first: revoke keys, block traffic, take the feature offline if needed. Stop the bleeding before diagnosing.

You need before starting: the actual incident ready request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the incident ready work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Contain first: revoke keys, block traffic, take the feature offline if needed. Stop the bleeding before diagnosing | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Write the postmortem blameless and specific; every lesson becomes a checklist or test | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (contain first: revoke keys, block traffic, take the feature offline if needed. Stop the bleeding before diagnosing.) because the output already looks finished.
- Rushing past step 2 (preserve evidence: logs, timestamps, affected records. Do not wipe the scene.) because the output already looks finished.
- Rushing past step 3 (scope honestly: what data, which users, since when. Unknown means say unknown.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For incident-ready, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (contain first: revoke keys, block traffic, take the feature offline if needed. Stop the bleeding before diagnosing), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches incident ready and anyone else sees the result, no. For a private draft nobody will act on, do step one (contain first: revoke keys, block traffic, take the feature offline if needed. Stop the bleeding before diagnosing) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For incident-ready, the risky gap is usually: speed of honesty beats perfection of statement.

**How do I know it worked?** The last step is done and evidenced: write the postmortem blameless and specific; every lesson becomes a checklist or test. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use incident-ready when the request sounds like: "this work comes up", "help me with incident ready", or any task where skipping contain first: revoke keys, block traffic, take the feature offline if needed. Stop the bleeding before diagnosing would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For incident-ready, the evidence must cover the final step: write the postmortem blameless and specific; every lesson becomes a checklist or test.

## Before and after

Before: contain first: revoke keys, block traffic, take the feature offline if needed. Stop the bleeding before diagnosing skipped, output looks finished, mistakes surface late.
After incident-ready: write the postmortem blameless and specific; every lesson becomes a checklist or test is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair incident-ready with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
