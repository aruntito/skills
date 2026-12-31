---
name: fast-default
description: "Make websites and apps fast by default instead of optimising later. Use when building pages, adding images or scripts, or when load time and Core Web Vitals are hurting users and ranking. Covers Ship less; compress and size images for their display size; cache static assets hard, version file names, keep HTML fresh; render the main content first. For anyone doing fast default with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.5.0"
---

# Fast By Default

Speed is a feature users feel before they see anything else.

## The method

1. **Ship less:** every script, font and image must earn its bytes.
2. Compress and size images for their display size; lazy-load below the fold.
3. Cache static assets hard, version file names, keep HTML fresh.
4. Render the main content first; defer everything the first screen does not need.
5. Measure on a mid-range phone on real network, not your desk machine.
6. Set a budget and check it in CI; regressions need a named reason.

## Rules

- A fast page on fibre can be unusable on the connection your users have.
- Third-party scripts are other people's performance decisions in your page.
- Teach the reflex: less shipped, measured on real devices.

## Craft reflex

Measure first, fix the biggest bottleneck, cache with invalidation plan, and verify speed on real device and network, not localhost.

## When to use this

Use fast-default when building pages, adding images or scripts, or when load time and Core Web Vitals are hurting users and ranking. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Make websites and apps fast by default instead of optimising later.

**Why:** Speed is a feature users feel before they see anything else. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when building pages, adding images or scripts, or when load time and Core Web Vitals are hurting users and ranking, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: **Ship less:** every script, font and image must earn its bytes. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when building pages, adding images or scripts, or when load time and Core Web Vitals are hurting users and ranking. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** Measure on a mid range phone on a real network, watching the first screen render, the Core Web Vitals, and the payload list of scripts, fonts and images that must each earn their bytes. Cache headers, versioned static files and a performance budget checked in CI show whether speed survives the next change.

**Why yes:** Because a fast page on fibre can be unusable on the connection your users have, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** An internal admin used by a few people on desktop fibre can accept a heavier page. Skipping the budget on a public page is false economy, since third party scripts make other people's performance decisions in your page and a slow first screen costs mobile users and ranking.

## Diagram

```mermaid
flowchart TD
    S0["Ship less"] --> S1["Compress and size images for their display"] --> S2["Cache static assets hard version file name"] --> S3["Render the main content first"] --> S4["Measure on a midrange phone on real networ"] --> S5["Set a budget and check it in CI"]
```

Read it top to bottom. Each box in fast default must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are building pages, adding images or scripts, or when load time and Core Web Vitals are hurting users and ranking. A careful run:

1. **Ship less:** every script, font and image must earn its bytes..
2. Compress and size images for their display size; lazy-load below the fold..
3. Cache static assets hard, version file names, keep HTML fresh..
4. Render the main content first; defer everything the first screen does not need..
5. Measure on a mid-range phone on real network, not your desk machine..
6. Set a budget and check it in CI; regressions need a named reason..

The output is the fast-default result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: a fast page on fibre can be unusable on the connection your users have.
- Ignoring this rule: third-party scripts are other people's performance decisions in your page.
- Ignoring this rule: teach the reflex: less shipped, measured on real devices.

## Finish checklist

- [ ] **Ship less:** every script, font and image must earn its bytes
- [ ] Compress and size images for their display size; lazy-load below the fold
- [ ] Cache static assets hard, version file names, keep HTML fresh
- [ ] Render the main content first; defer everything the first screen does not need
- [ ] Measure on a mid-range phone on real network, not your desk machine
- [ ] Set a budget and check it in CI; regressions need a named reason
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

Checklist items to pass: 9. Description length: 426 characters, written to trigger this skill and not its neighbours.

Plain rule for fast default: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Make websites and apps fast by default instead of optimising later.

Start here: **Ship less:** every script, font and image must earn its bytes.

You need before starting: the actual fast default request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the fast default work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: **Ship less:** every script, font and image must earn its bytes | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Set a budget and check it in CI; regressions need a named reason | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (**Ship less:** every script, font and image must earn its bytes.) because the output already looks finished.
- Rushing past step 2 (compress and size images for their display size; lazy-load below the fold.) because the output already looks finished.
- Rushing past step 3 (cache static assets hard, version file names, keep HTML fresh.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For fast-default, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (**Ship less:** every script, font and image must earn its bytes), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches fast default and anyone else sees the result, no. For a private draft nobody will act on, do step one (**Ship less:** every script, font and image must earn its bytes) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For fast-default, the risky gap is usually: a fast page on fibre can be unusable on the connection your users have.

**How do I know it worked?** The last step is done and evidenced: set a budget and check it in CI; regressions need a named reason. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use fast-default when the request sounds like: "load time and Core Web Vitals are hurting users and ranking", "help me with fast default", or any task where skipping **Ship less:** every script, font and image must earn its bytes would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For fast-default, the evidence must cover the final step: set a budget and check it in CI; regressions need a named reason.

## Before and after

Before: **Ship less:** every script, font and image must earn its bytes skipped, output looks finished, mistakes surface late.
After fast-default: set a budget and check it in CI; regressions need a named reason is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair fast-default with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
