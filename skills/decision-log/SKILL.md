---
name: decision-log
description: "Record decisions so teams and AIs stop relitigating them. Use when choices keep reopening, handovers lose context, or architecture and product calls need a trail. Covers one entry per decision; record what would change the decision; link evidence; keep it where the work lives, searchable, one canonical place. For anyone doing decision log with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.8.0"
---

# Decision Log

Undocumented decisions get remade monthly. A log turns arguments into references.

## The method

1. One entry per decision: date, decision, owner, alternatives considered, why.
2. Record what would change the decision; new evidence reopens, opinions do not.
3. Link evidence: data, tests, customer quotes, not just conclusions.
4. Keep it where the work lives, searchable, one canonical place.
5. Mark superseded decisions, never delete them; history prevents repeats.
6. Review quarterly for decisions whose assumptions expired.

## Rules

- We decided that is not a record; the entry is.
- Proposals and decisions live in separate lists, always.
- Teach the reflex: date, owner, alternatives, revisit trigger.

## Planning reflex

One entry per decision: what, why, evidence, and what would change it. Keep it where the work lives, one canonical searchable place, so nothing gets relitigated.

## When to use this

Use decision-log when choices keep reopening, handovers lose context, or architecture and product calls need a trail. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Record decisions so teams and AIs stop relitigating them.

**Why:** Undocumented decisions get remade monthly. A log turns arguments into references. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when choices keep reopening, handovers lose context, or architecture and product calls need a trail, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: One entry per decision: date, decision, owner, alternatives considered, why. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when choices keep reopening, handovers lose context, or architecture and product calls need a trail. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** Keep entries in one canonical, searchable log beside the repo or product docs, linked from the architecture notes and pull requests they affect. It is judged months later during a handover or a reopened argument, when a dated entry with owner, alternatives, evidence and revisit trigger settles the question, and superseded entries remain visible rather than deleted.

**Why yes:** Because we decided that is not a record; the entry is, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A reversible personal choice that nobody else will revisit does not need a formal entry. Skipping the log for architecture, pricing or vendor calls is false economy, because undocumented decisions get remade monthly and new opinions reopen what only new evidence should reopen.

## Diagram

```mermaid
flowchart TD
    S0["One entry per decision"] --> S1["Record what would change the decision"] --> S2["Link evidence"] --> S3["Keep it where the work lives searchable on"] --> S4["Mark superseded decisions never delete the"] --> S5["Review quarterly for decisions whose assum"]
```

Read it top to bottom. Each box in decision log must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are choices keep reopening, handovers lose context, or architecture and product calls need a trail. A careful run:

1. One entry per decision: date, decision, owner, alternatives considered, why..
2. Record what would change the decision; new evidence reopens, opinions do not..
3. Link evidence: data, tests, customer quotes, not just conclusions..
4. Keep it where the work lives, searchable, one canonical place..
5. Mark superseded decisions, never delete them; history prevents repeats..
6. Review quarterly for decisions whose assumptions expired..

The output is the decision-log result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: we decided that is not a record; the entry is.
- Ignoring this rule: proposals and decisions live in separate lists, always.
- Ignoring this rule: teach the reflex: date, owner, alternatives, revisit trigger.

## Finish checklist

- [ ] One entry per decision: date, decision, owner, alternatives considered, why
- [ ] Record what would change the decision; new evidence reopens, opinions do not
- [ ] Link evidence: data, tests, customer quotes, not just conclusions
- [ ] Keep it where the work lives, searchable, one canonical place
- [ ] Mark superseded decisions, never delete them; history prevents repeats
- [ ] Review quarterly for decisions whose assumptions expired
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

Checklist items to pass: 9. Description length: 388 characters, written to trigger this skill and not its neighbours.

Plain rule for decision log: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Record decisions so teams and AIs stop relitigating them.

Start here: One entry per decision: date, decision, owner, alternatives considered, why.

You need before starting: the actual decision log request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the decision log work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: One entry per decision: date, decision, owner, alternatives considered, why | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Review quarterly for decisions whose assumptions expired | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (one entry per decision: date, decision, owner, alternatives considered, why.) because the output already looks finished.
- Rushing past step 2 (record what would change the decision; new evidence reopens, opinions do not.) because the output already looks finished.
- Rushing past step 3 (link evidence: data, tests, customer quotes, not just conclusions.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For decision-log, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (one entry per decision: date, decision, owner, alternatives considered, why), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches decision log and anyone else sees the result, no. For a private draft nobody will act on, do step one (one entry per decision: date, decision, owner, alternatives considered, why) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For decision-log, the risky gap is usually: we decided that is not a record; the entry is.

**How do I know it worked?** The last step is done and evidenced: review quarterly for decisions whose assumptions expired. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use decision-log when the request sounds like: "this work comes up", "help me with decision log", or any task where skipping one entry per decision: date, decision, owner, alternatives considered, why would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For decision-log, the evidence must cover the final step: review quarterly for decisions whose assumptions expired.

## Before and after

Before: one entry per decision: date, decision, owner, alternatives considered, why skipped, output looks finished, mistakes surface late.
After decision-log: review quarterly for decisions whose assumptions expired is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair decision-log with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
