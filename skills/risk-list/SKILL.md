---
name: risk-list
description: "Track project risks before they become incidents. Use when planning launches, migrations, partnerships or anything where one failure can sink the outcome. Covers list risks as cause, event, impact; score likelihood and impact; for each top risk; review weekly. For anyone doing risk list with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.8.0"
---

# Risk Register

Risks written down get managed. Risks in heads get discovered at the worst moment.

## The method

1. List risks as cause, event, impact: if X happens, Y breaks, costing Z.
2. Score likelihood and impact; own the top five with named mitigations.
3. For each top risk: prevention, detection signal, and response if it lands.
4. Review weekly; risks expire, grow and change owners.
5. Include people and vendor risks, not only technical ones.
6. Accept some risks in writing; unowned acceptance is just hope.

## Rules

- A risk with no owner and no signal is a surprise scheduled.
- Mitigation cheaper than the incident is the whole point.
- Teach the reflex: named, scored, owned, signalled.

## Planning reflex

Write each risk as cause, event, impact. Score likelihood and impact, give every top risk an owner and a trigger, review weekly before it becomes an incident.

## When to use this

Use risk-list when planning launches, migrations, partnerships or anything where one failure can sink the outcome. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Track project risks before they become incidents.

**Why:** Risks written down get managed. Risks in heads get discovered at the worst moment. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when planning launches, migrations, partnerships or anything where one failure can sink the outcome, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: List risks as cause, event, impact: if X happens, Y breaks, costing Z. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when planning launches, migrations, partnerships or anything where one failure can sink the outcome. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** In the launch plan, migration runbook, or partnership document, where the top five risks each carry a named owner, a detection signal, a response, and a review date. Accepted risks belong there in writing too, not in someone's head.

**Why yes:** Because a risk with no owner and no signal is a surprise scheduled, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A small reversible experiment can carry its risk in a one-line note. When one vendor, person, payment, or data failure can sink the outcome, leaving risks unwritten means discovering them at the moment they are most expensive.

## Diagram

```mermaid
flowchart TD
    S0["List risks as cause event impact"] --> S1["Score likelihood and impact"] --> S2["For each top risk"] --> S3["Review weekly"] --> S4["Include people and vendor risks not only t"] --> S5["Accept some risks in writing"]
```

Read it top to bottom. Each box in risk list must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are planning launches, migrations, partnerships or anything where one failure can sink the outcome. A careful run:

1. List risks as cause, event, impact: if X happens, Y breaks, costing Z..
2. Score likelihood and impact; own the top five with named mitigations..
3. For each top risk: prevention, detection signal, and response if it lands..
4. Review weekly; risks expire, grow and change owners..
5. Include people and vendor risks, not only technical ones..
6. Accept some risks in writing; unowned acceptance is just hope..

The output is the risk-list result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: a risk with no owner and no signal is a surprise scheduled.
- Ignoring this rule: mitigation cheaper than the incident is the whole point.
- Ignoring this rule: teach the reflex: named, scored, owned, signalled.

## Finish checklist

- [ ] List risks as cause, event, impact: if X happens, Y breaks, costing Z
- [ ] Score likelihood and impact; own the top five with named mitigations
- [ ] For each top risk: prevention, detection signal, and response if it lands
- [ ] Review weekly; risks expire, grow and change owners
- [ ] Include people and vendor risks, not only technical ones
- [ ] Accept some risks in writing; unowned acceptance is just hope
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

Checklist items to pass: 9. Description length: 335 characters, written to trigger this skill and not its neighbours.

Plain rule for risk list: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Track project risks before they become incidents.

Start here: List risks as cause, event, impact: if X happens, Y breaks, costing Z.

You need before starting: the actual risk list request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the risk list work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: List risks as cause, event, impact: if X happens, Y breaks, costing Z | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Accept some risks in writing; unowned acceptance is just hope | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (list risks as cause, event, impact: if X happens, Y breaks, costing Z.) because the output already looks finished.
- Rushing past step 2 (score likelihood and impact; own the top five with named mitigations.) because the output already looks finished.
- Rushing past step 3 (for each top risk: prevention, detection signal, and response if it lands.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For risk-list, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (list risks as cause, event, impact: if X happens, Y breaks, costing Z), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches risk list and anyone else sees the result, no. For a private draft nobody will act on, do step one (list risks as cause, event, impact: if X happens, Y breaks, costing Z) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For risk-list, the risky gap is usually: a risk with no owner and no signal is a surprise scheduled.

**How do I know it worked?** The last step is done and evidenced: accept some risks in writing; unowned acceptance is just hope. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use risk-list when the request sounds like: "this work comes up", "help me with risk list", or any task where skipping list risks as cause, event, impact: if X happens, Y breaks, costing Z would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For risk-list, the evidence must cover the final step: accept some risks in writing; unowned acceptance is just hope.

## Before and after

Before: list risks as cause, event, impact: if X happens, Y breaks, costing Z skipped, output looks finished, mistakes surface late.
After risk-list: accept some risks in writing; unowned acceptance is just hope is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair risk-list with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
