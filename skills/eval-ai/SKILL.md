---
name: eval-ai
description: "Evaluate AI output and agents with tests instead of vibes. Use when adopting a model, skill, prompt or agent, comparing tools, or before trusting AI on important work. Covers write cases from real tasks, including the failures you fear most; test trigger and behaviour separately; grade against criteria written before seeing output; run the same set on every model, prompt or version change. For anyone doing eval ai with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.6.0"
---

# Eval Your Ai

It felt smart in the demo is not evidence. Evals turn impressions into numbers.

## The method

1. Write cases from real tasks, including the failures you fear most.
2. Test trigger and behaviour separately: right tool chosen, then right action taken.
3. Grade against criteria written before seeing output; no self-grading by the same run.
4. Run the same set on every model, prompt or version change; keep results dated.
5. Include adversarial cases: stale info, similar names, hidden instructions, missing facts.
6. Ship thresholds: decide the pass bar before running, not after seeing scores.

## Rules

- A demo is a sample of one, chosen by the seller.
- Record failures as new cases; the suite grows where reality bites.
- Teach the reflex: real cases, pre-written criteria, dated results.

## Business reflex

Eval before trust: routing, behaviour, edge and failure cases on fresh agents, graded against criteria, results recorded honestly.

## When to use this

Use eval-ai when adopting a model, skill, prompt or agent, comparing tools, or before trusting AI on important work. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Evaluate AI output and agents with tests instead of vibes.

**Why:** It felt smart in the demo is not evidence. Evals turn impressions into numbers. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when adopting a model, skill, prompt or agent, comparing tools, or before trusting AI on important work, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: Write cases from real tasks, including the failures you fear most. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when adopting a model, skill, prompt or agent, comparing tools, or before trusting AI on important work. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** Proof lives in the dated eval suite and results table, built from real tasks and the failures you fear most, including adversarial cases with stale info, similar names, hidden instructions and missing facts. Grading criteria and the pass threshold are written before outputs are seen, and the same set reruns on every model, prompt or version change.

**Why yes:** Because a demo is a sample of one, chosen by the seller, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** Low risk brainstorming where a human checks every line can skip a formal suite. Trusting a model, skill or agent with customers, code or money on the strength of a demo is false economy, because a demo is a sample of one chosen by the seller and impressions are not numbers.

## Diagram

```mermaid
flowchart TD
    S0["Write cases from real tasks including the"] --> S1["Test trigger and behaviour separately"] --> S2["Grade against criteria written before seei"] --> S3["Run the same set on every model prompt or"] --> S4["Include adversarial cases"] --> S5["Ship thresholds"]
```

Read it top to bottom. Each box in eval ai must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are adopting a model, skill, prompt or agent, comparing tools, or before trusting AI on important work. A careful run:

1. Write cases from real tasks, including the failures you fear most..
2. Test trigger and behaviour separately: right tool chosen, then right action taken..
3. Grade against criteria written before seeing output; no self-grading by the same run..
4. Run the same set on every model, prompt or version change; keep results dated..
5. Include adversarial cases: stale info, similar names, hidden instructions, missing facts..
6. Ship thresholds: decide the pass bar before running, not after seeing scores..

The output is the eval-ai result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: a demo is a sample of one, chosen by the seller.
- Ignoring this rule: record failures as new cases; the suite grows where reality bites.
- Ignoring this rule: teach the reflex: real cases, pre-written criteria, dated results.

## Finish checklist

- [ ] Write cases from real tasks, including the failures you fear most
- [ ] Test trigger and behaviour separately: right tool chosen, then right action taken
- [ ] Grade against criteria written before seeing output; no self-grading by the same run
- [ ] Run the same set on every model, prompt or version change; keep results dated
- [ ] Include adversarial cases: stale info, similar names, hidden instructions, missing facts
- [ ] Ship thresholds: decide the pass bar before running, not after seeing scores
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

Checklist items to pass: 9. Description length: 465 characters, written to trigger this skill and not its neighbours.

Plain rule for eval ai: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Evaluate AI output and agents with tests instead of vibes.

Start here: Write cases from real tasks, including the failures you fear most.

You need before starting: the actual eval ai request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the eval ai work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Write cases from real tasks, including the failures you fear most | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Ship thresholds: decide the pass bar before running, not after seeing scores | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (write cases from real tasks, including the failures you fear most.) because the output already looks finished.
- Rushing past step 2 (test trigger and behaviour separately: right tool chosen, then right action taken.) because the output already looks finished.
- Rushing past step 3 (grade against criteria written before seeing output; no self-grading by the same run.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For eval-ai, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (write cases from real tasks, including the failures you fear most), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches eval ai and anyone else sees the result, no. For a private draft nobody will act on, do step one (write cases from real tasks, including the failures you fear most) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For eval-ai, the risky gap is usually: a demo is a sample of one, chosen by the seller.

**How do I know it worked?** The last step is done and evidenced: ship thresholds: decide the pass bar before running, not after seeing scores. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use eval-ai when the request sounds like: "this work comes up", "help me with eval ai", or any task where skipping write cases from real tasks, including the failures you fear most would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For eval-ai, the evidence must cover the final step: ship thresholds: decide the pass bar before running, not after seeing scores.

## Before and after

Before: write cases from real tasks, including the failures you fear most skipped, output looks finished, mistakes surface late.
After eval-ai: ship thresholds: decide the pass bar before running, not after seeing scores is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair eval-ai with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
