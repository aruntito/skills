---
name: ab-tests
description: "Run A/B tests that produce decisions, not noise. Use when testing pricing, pages, onboarding or features, or when results look too good. Covers hypothesis, primary metric and minimum effect written before launch; sample size and duration calculated; no peeking and stopping early on luck; one change per test. For anyone doing ab tests with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "2.0.0"
---

# Ab Testing

Most A/B tests are underpowered stories. Design for a decision before starting.

## The method

1. Hypothesis, primary metric and minimum effect written before launch.
2. Sample size and duration calculated.
3. No peeking and stopping early on luck.
4. One change per test.
5. Segments defined in advance.
6. Ship, iterate or kill based on result.
7. Record it either way.
8. Guardrail metrics watched: refunds, complaints, performance.

## Rules

- Statistical significance is not business significance.
- Testing tiny traffic produces confident nonsense.
- Teach the reflex: hypothesis first, powered, decided.

## Ops reflex

One hypothesis, enough sample, pre-set metric and duration. No peeking to significance, ship winner, record loser learnings.

## When to use this

Use ab-tests when testing pricing, pages, onboarding or features, or when results look too good. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Run A/B tests that produce decisions, not noise.

**Why:** Most A/B tests are underpowered stories. Design for a decision before starting. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when testing pricing, pages, onboarding or features, or when results look too good, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 8 method steps below in order, starting with: Hypothesis, primary metric and minimum effect written before launch. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when testing pricing, pages, onboarding or features, or when results look too good. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** The experiment record is where this is judged: the written hypothesis, primary metric and minimum effect, the sample size calculation, and the ship, iterate or kill decision logged next to the dashboard. Guardrail numbers for refunds, complaints and performance belong in that same record, not in a separate chat thread nobody can find later.

**Why yes:** Because statistical significance is not business significance, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A tiny reversible copy tweak on low traffic is better judged qualitatively than with a formal powered test that will never reach significance. But on pricing, onboarding or a feature rollout, skipping the sample calculation or peeking and stopping early turns noise into a revenue decision, which is exactly the confident nonsense this method prevents.

## Diagram

```mermaid
flowchart TD
    S0["Hypothesis primary metric and minimum effe"] --> S1["Sample size and duration calculated"] --> S2["no peeking and stopping early on luck"] --> S3["One change per test"] --> S4["segments defined in advance"] --> S5["Ship iterate or kill based on result"] --> S6["record it either way"] --> S7["Guardrail metrics watched"]
```

Read it top to bottom. Each box in ab tests must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are testing pricing, pages, onboarding or features, or when results look too good. A careful run:

1. Hypothesis, primary metric and minimum effect written before launch..
2. Sample size and duration calculated..
3. No peeking and stopping early on luck..
4. One change per test..
5. Segments defined in advance..
6. Ship, iterate or kill based on result..
7. Record it either way..
8. Guardrail metrics watched: refunds, complaints, performance..

The output is the ab-tests result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: statistical significance is not business significance.
- Ignoring this rule: testing tiny traffic produces confident nonsense.
- Ignoring this rule: teach the reflex: hypothesis first, powered, decided.

## Finish checklist

- [ ] Hypothesis, primary metric and minimum effect written before launch
- [ ] Sample size and duration calculated
- [ ] No peeking and stopping early on luck
- [ ] One change per test
- [ ] Segments defined in advance
- [ ] Ship, iterate or kill based on result
- [ ] Record it either way
- [ ] Guardrail metrics watched: refunds, complaints, performance
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 8. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Checklist items to pass: 11. Description length: 383 characters, written to trigger this skill and not its neighbours.

Plain rule for ab tests: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Run A/B tests that produce decisions, not noise.

Start here: Hypothesis, primary metric and minimum effect written before launch.

You need before starting: the actual ab tests request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the ab tests work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Hypothesis, primary metric and minimum effect written before launch | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Guardrail metrics watched: refunds, complaints, performance | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (hypothesis, primary metric and minimum effect written before launch.) because the output already looks finished.
- Rushing past step 2 (sample size and duration calculated.) because the output already looks finished.
- Rushing past step 3 (no peeking and stopping early on luck.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For ab-tests, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (hypothesis, primary metric and minimum effect written before launch), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches ab tests and anyone else sees the result, no. For a private draft nobody will act on, do step one (hypothesis, primary metric and minimum effect written before launch) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For ab-tests, the risky gap is usually: statistical significance is not business significance.

**How do I know it worked?** The last step is done and evidenced: guardrail metrics watched: refunds, complaints, performance. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use ab-tests when the request sounds like: "results look too good", "help me with ab tests", or any task where skipping hypothesis, primary metric and minimum effect written before launch would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For ab-tests, the evidence must cover the final step: guardrail metrics watched: refunds, complaints, performance.

## Before and after

Before: hypothesis, primary metric and minimum effect written before launch skipped, output looks finished, mistakes surface late.
After ab-tests: guardrail metrics watched: refunds, complaints, performance is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair ab-tests with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
