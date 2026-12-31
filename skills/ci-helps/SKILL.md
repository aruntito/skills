---
name: ci-helps
description: "Set up CI that catches real problems fast. Use when builds are slow, flaky or ignored, or adding tests, lint and checks to a repo. Covers fast checks first; slow suites parallelised; flaky tests quarantined and fixed on a clock, never retried into green; required checks protect main. For anyone doing ci helps with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "2.0.0"
---

# Ci That Helps

CI people ignore is worse than none; it trains merging red.

## The method

1. Fast checks first: lint, types, unit tests in minutes.
2. Slow suites parallelised.
3. Flaky tests quarantined and fixed on a clock, never retried into green.
4. Required checks protect main.
5. Exact head commit verified, not a stale run.
6. Cache dependencies.
7. Measure CI time like product latency.
8. Failure messages say what broke and where, first line.

## Rules

- Never merge on red and hope.
- CI green is evidence, not proof of live behaviour.
- Teach the reflex: fast, required, flaky fixed.

## Ops reflex

CI catches breakage before merge: build, tests, lint, security scan. Fast feedback, flaky tests fixed not ignored, green means mergeable.

## When to use this

Use ci-helps when builds are slow, flaky or ignored, or adding tests, lint and checks to a repo. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Set up CI that catches real problems fast.

**Why:** CI people ignore is worse than none; it trains merging red. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when builds are slow, flaky or ignored, or adding tests, lint and checks to a repo, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 8 method steps below in order, starting with: Fast checks first: lint, types, unit tests in minutes. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when builds are slow, flaky or ignored, or adding tests, lint and checks to a repo. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** On the pull request, in the required checks running against the exact head commit, with failure messages whose first line says what broke and where. Branch protection settings, the flaky test quarantine list and the CI duration trend are the rest of the proof, because a green tick on a stale run proves nothing.

**Why yes:** Because never merge on red and hope, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A solo throwaway repo with no merge gate can run a minimal check or none. On shared main or anything that releases to users, retrying flaky tests into green or merging on red to save minutes trains everyone to ignore CI, and then it is worse than having none at all.

## Diagram

```mermaid
flowchart TD
    S0["Fast checks first"] --> S1["slow suites parallelised"] --> S2["Flaky tests quarantined and fixed on a clo"] --> S3["Required checks protect main"] --> S4["exact head commit verified not a stale run"] --> S5["Cache dependencies"] --> S6["measure CI time like product latency"] --> S7["Failure messages say what broke and where"]
```

Read it top to bottom. Each box in ci helps must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are builds are slow, flaky or ignored, or adding tests, lint and checks to a repo. A careful run:

1. Fast checks first: lint, types, unit tests in minutes..
2. Slow suites parallelised..
3. Flaky tests quarantined and fixed on a clock, never retried into green..
4. Required checks protect main..
5. Exact head commit verified, not a stale run..
6. Cache dependencies..
7. Measure CI time like product latency..
8. Failure messages say what broke and where, first line..

The output is the ci-helps result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: never merge on red and hope.
- Ignoring this rule: cI green is evidence, not proof of live behaviour.
- Ignoring this rule: teach the reflex: fast, required, flaky fixed.

## Finish checklist

- [ ] Fast checks first: lint, types, unit tests in minutes
- [ ] Slow suites parallelised
- [ ] Flaky tests quarantined and fixed on a clock, never retried into green
- [ ] Required checks protect main
- [ ] Exact head commit verified, not a stale run
- [ ] Cache dependencies
- [ ] Measure CI time like product latency
- [ ] Failure messages say what broke and where, first line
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

Checklist items to pass: 11. Description length: 358 characters, written to trigger this skill and not its neighbours.

Plain rule for ci helps: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Set up CI that catches real problems fast.

Start here: Fast checks first: lint, types, unit tests in minutes.

You need before starting: the actual ci helps request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the ci helps work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Fast checks first: lint, types, unit tests in minutes | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Failure messages say what broke and where, first line | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (fast checks first: lint, types, unit tests in minutes.) because the output already looks finished.
- Rushing past step 2 (slow suites parallelised.) because the output already looks finished.
- Rushing past step 3 (flaky tests quarantined and fixed on a clock, never retried into green.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For ci-helps, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (fast checks first: lint, types, unit tests in minutes), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches ci helps and anyone else sees the result, no. For a private draft nobody will act on, do step one (fast checks first: lint, types, unit tests in minutes) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For ci-helps, the risky gap is usually: never merge on red and hope.

**How do I know it worked?** The last step is done and evidenced: failure messages say what broke and where, first line. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use ci-helps when the request sounds like: "this work comes up", "help me with ci helps", or any task where skipping fast checks first: lint, types, unit tests in minutes would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For ci-helps, the evidence must cover the final step: failure messages say what broke and where, first line.

## Before and after

Before: fast checks first: lint, types, unit tests in minutes skipped, output looks finished, mistakes surface late.
After ci-helps: failure messages say what broke and where, first line is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair ci-helps with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
