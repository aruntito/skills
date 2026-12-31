---
name: mobile-basics
description: "Build mobile apps that feel native and survive real devices. Use when starting iOS/Android or cross-platform apps, or fixing jank, crashes and store rejection risks. Covers test on mid-range Android and older iPhone, not only flagship; offline first for core flows; sync conflicts resolved visibly, never silently; respect platform patterns for navigation, gestures and permissions. For anyone doing mobile basics with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "2.0.0"
---

# Mobile App Basics

Phones are slow, networks lie, screens vary. Design for the worst device your users own.

## The method

1. Test on mid-range Android and older iPhone, not only flagship simulators.
2. Offline first for core flows.
3. Sync conflicts resolved visibly, never silently.
4. Respect platform patterns for navigation, gestures and permissions.
5. Ask permission in context.
6. Crash reporting and staged rollout from v1.
7. Battery and data use measured.

## Rules

- App size and startup time are features.
- Review guidelines read before building, not before submitting.
- Teach the reflex: worst device, offline core, staged rollout.

## Ops reflex

Design for small screens, touch, offline and battery. Large targets, fast startup, graceful poor network, test on real devices.

## When to use this

Use mobile-basics when starting iOS/Android or cross-platform apps, or fixing jank, crashes and store rejection risks. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Build mobile apps that feel native and survive real devices.

**Why:** Phones are slow, networks lie, screens vary. Design for the worst device your users own. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when starting iOS/Android or cross-platform apps, or fixing jank, crashes and store rejection risks, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 7 method steps below in order, starting with: Test on mid-range Android and older iPhone, not only flagship simulators. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when starting iOS/Android or cross-platform apps, or fixing jank, crashes and store rejection risks. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** On the cheapest Android phone in your test drawer, on an older iPhone with storage nearly full, and in the app store review queue. Crash reports, staged rollout metrics, and one-star reviews about battery drain are where the proof shows up after release.

**Why yes:** Because app size and startup time are features, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A throwaway prototype for one demo can skip offline sync and staged rollout. Once real users keep data only in the app, skipping conflict handling or permission timing turns a small update into lost work and store rejection.

## Diagram

```mermaid
flowchart TD
    S0["Test on midrange Android and older iPhone"] --> S1["Offline first for core flows"] --> S2["sync conflicts resolved visibly never sile"] --> S3["Respect platform patterns for navigation g"] --> S4["ask permission in context"] --> S5["Crash reporting and staged rollout from v1"] --> S6["battery and data use measured"]
```

Read it top to bottom. Each box in mobile basics must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are starting iOS/Android or cross-platform apps, or fixing jank, crashes and store rejection risks. A careful run:

1. Test on mid-range Android and older iPhone, not only flagship simulators..
2. Offline first for core flows..
3. Sync conflicts resolved visibly, never silently..
4. Respect platform patterns for navigation, gestures and permissions..
5. Ask permission in context..
6. Crash reporting and staged rollout from v1..
7. Battery and data use measured..

The output is the mobile-basics result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: app size and startup time are features.
- Ignoring this rule: review guidelines read before building, not before submitting.
- Ignoring this rule: teach the reflex: worst device, offline core, staged rollout.

## Finish checklist

- [ ] Test on mid-range Android and older iPhone, not only flagship simulators
- [ ] Offline first for core flows
- [ ] Sync conflicts resolved visibly, never silently
- [ ] Respect platform patterns for navigation, gestures and permissions
- [ ] Ask permission in context
- [ ] Crash reporting and staged rollout from v1
- [ ] Battery and data use measured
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

Checklist items to pass: 10. Description length: 461 characters, written to trigger this skill and not its neighbours.

Plain rule for mobile basics: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Build mobile apps that feel native and survive real devices.

Start here: Test on mid-range Android and older iPhone, not only flagship simulators.

You need before starting: the actual mobile basics request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the mobile basics work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Test on mid-range Android and older iPhone, not only flagship simulators | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: battery and data use measured | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (test on mid-range Android and older iPhone, not only flagship simulators.) because the output already looks finished.
- Rushing past step 2 (offline first for core flows.) because the output already looks finished.
- Rushing past step 3 (sync conflicts resolved visibly, never silently.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For mobile-basics, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (test on mid-range Android and older iPhone, not only flagship simulators), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches mobile basics and anyone else sees the result, no. For a private draft nobody will act on, do step one (test on mid-range Android and older iPhone, not only flagship simulators) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For mobile-basics, the risky gap is usually: app size and startup time are features.

**How do I know it worked?** The last step is done and evidenced: battery and data use measured. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use mobile-basics when the request sounds like: "this work comes up", "help me with mobile basics", or any task where skipping test on mid-range Android and older iPhone, not only flagship simulators would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For mobile-basics, the evidence must cover the final step: battery and data use measured.

## Before and after

Before: test on mid-range Android and older iPhone, not only flagship simulators skipped, output looks finished, mistakes surface late.
After mobile-basics: battery and data use measured is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair mobile-basics with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
