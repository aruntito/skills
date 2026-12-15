---
name: risk-list
description: Track project risks before they become incidents. Use when planning launches, migrations, partnerships or anything where one failure can sink the outcome. Covers: list risks as cause, event, impact; score likelihood and impact; for each top risk; review weekly. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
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

## When to use this

Use risk-list when when planning launches, migrations, partnerships or anything where one failure can sink the outcome. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Track project risks before they become incidents.

**Why:** Risks written down get managed. Risks in heads get discovered at the worst moment. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Founders, builders, creators, freelancers and teams using an AI agent for this work, and the AI itself, which needs explicit guardrails instead of vibes. Beginners get a safe default path; experienced operators get a checklist that catches the step they would have skipped under time pressure.

**How:** Follow the method in order: List risks as cause, event, impact; Score likelihood and impact; own the top five with named mitigations; For each top risk; Review weekly; risks expire, grow and change owners; Include people and vendor risks, not only technical ones; Accept some risks in writing; unowned acceptance is just hope; List risks as cause, event, impact; Score likelihood and impact; own the top five with named mitigations; For each top risk; Review weekly; risks expire, grow and change owners; Include people and vendor risks, not only technical ones; Accept some risks in writing; unowned acceptance is just hope. Each step produces evidence for the next; skipping a step is a decision that must be named, not an accident.

**When:** Use it when when planning launches, migrations, partnerships or anything where one failure can sink the outcome. Earlier is cheaper: most corrections in this area cost ten times more after launch, sending, merging or publishing.

**Where:** In the repo, document, thread or product surface where the work actually lives, so the next person or agent finds the evidence in context, not in a chat that scrolls away.

**Why yes:** Because the cost is minutes of structure and the payoff is fewer reworks, fewer broken promises, and results another person can verify without trusting your memory.

**Why not:** Do not apply it mechanically to trivial, reversible, low-stakes tasks where the overhead exceeds the risk, and do not let the checklist replace judgement: if reality contradicts the method, name the contradiction, adapt, and record why.

## Diagram

```mermaid
flowchart TD
    S0["List risks as cause event impact"] --> S1["Score likelihood and impact"] --> S2["For each top risk"] --> S3["Review weekly"] --> S4["Include people and vendor risks not only t"] --> S5["Accept some risks in writing"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. List risks as cause, event, impact: if X happens, Y breaks, costing Z.
2. Score likelihood and impact; own the top five with named mitigations.
3. For each top risk: prevention, detection signal, and response if it lands.
4. Review weekly; risks expire, grow and change owners.
5. Include people and vendor risks, not only technical ones.
6. Accept some risks in writing; unowned acceptance is just hope.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- A risk with no owner and no signal is a surprise scheduled.
- Mitigation cheaper than the incident is the whole point.
- Teach the reflex: named, scored, owned, signalled.

## Finish checklist

- [ ] List risks as cause event impact
- [ ] Score likelihood and impact
- [ ] For each top risk
- [ ] Review weekly
- [ ] Include people and vendor risks not only t
- [ ] Accept some risks in writing
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 12. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Illustrative chart, effort against rework. This is a shape to think with, not measured data:

```mermaid
xychart-beta
    title "Structure early vs rework late (illustrative)"
    x-axis ["Skip steps", "Some steps", "Full method"]
    y-axis "Relative cost" 0 --> 10
    bar [9, 5, 2]
```

Plain rule: spend the small cost early, in the open, where it is cheap. Late fixes are private, rushed and expensive.

## Quick start

In one line: Track project risks before they become incidents.

Start here: List risks as cause, event, impact: if X happens, Y breaks, costing Z.

You need before starting: the real request, the real audience or user, access to the place where the work lives, and permission for any step that sends, publishes, pays or deletes.

You get at the end: the finished work, the evidence it was checked, the open risks named, and the next step with an owner.

## Do and do not

| Do | Do not |
| --- | --- |
| Follow the steps in order and keep evidence | Skip steps silently and hope |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Stop and ask when permission is missing | Push through irreversible steps |

## Common mistakes

- A risk with no owner and no signal is a surprise scheduled.
- Mitigation cheaper than the incident is the whole point.
- Teach the reflex: named, scored, owned, signalled.

## If it goes wrong

Stop. Say what happened, what it affected, and what is still true. Fix the smallest cause first, verify again, and write the lesson into the checklist so the same failure cannot repeat quietly. Hiding a mistake costs more than the mistake.

## Questions people ask

**Is this overkill for small work?** For tiny reversible work, use the short version: first step, last check, done. For anything public, paid, sent in your name or hard to undo, use the full method.

**What if a step cannot be done?** Name it, say why, and get a decision. A named gap is manageable. A hidden gap is a future incident.

**How do I know it worked?** The finish checklist is complete and the live result matches the original request. Effort is not evidence.

## Related skills

Start with brief-first when the request is vague, think-first before acting, and verify-first before claiming anything is done. Then use the specialist skill for the task itself.
