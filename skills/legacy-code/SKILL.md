---
name: legacy-code
description: "Work safely in legacy codebases. Use when inheriting old systems, fixing bugs in feared code, or planning modernisation without a rewrite fantasy. Covers map entry points, data flows and who depends on what before changing; characterisation tests around the area you must touch; strangle fig; document surprises as you find them for the next person. For anyone doing legacy code with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "2.1.0"
---

# Legacy Code

Legacy code is code that makes money and lacks tests. Respect both facts.

## The method

1. Map entry points, data flows and who depends on what before changing.
2. Characterisation tests around the area you must touch.
3. Strangle fig: new capability beside old, migrate traffic gradually.
4. Document surprises as you find them for the next person.
5. Budget modernisation as risk reduction with measurable payoff.

## Rules

- Rewrites underestimate hidden behaviour every time.
- The original authors had constraints you cannot see.
- Teach the reflex: map, characterise, strangle gradually.

## Life reflex

Understand before touching, characterisation tests, strangler pattern. Respect why it exists, improve seam by seam, document traps.

## When to use this

Use legacy-code when inheriting old systems, fixing bugs in feared code, or planning modernisation without a rewrite fantasy. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Work safely in legacy codebases.

**Why:** Legacy code is code that makes money and lacks tests. Respect both facts. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when inheriting old systems, fixing bugs in feared code, or planning modernisation without a rewrite fantasy, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 5 method steps below in order, starting with: Map entry points, data flows and who depends on what before changing. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when inheriting old systems, fixing bugs in feared code, or planning modernisation without a rewrite fantasy. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** In the map of entry points and data flows, the characterisation tests around the seam being touched, the strangler route where new capability runs beside old, and the notes documenting surprises for the next person. Production behaviour, not the elegance of the new code, is where safety is judged.

**Why yes:** Because rewrites underestimate hidden behaviour every time, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** Dead code with no users, no data and no dependents can simply be deleted without ceremony. Skipping mapping and characterisation tests in feared, revenue carrying code to save days is dangerous, because hidden behaviour and unseen constraints surface as outages, and a rewrite fantasy usually underestimates both.

## Diagram

```mermaid
flowchart TD
    S0["Map entry points data flows and who depend"] --> S1["Characterisation tests around the area you"] --> S2["Strangle fig"] --> S3["Document surprises as you find them for th"] --> S4["Budget modernisation as risk reduction wit"]
```

Read it top to bottom. Each box in legacy code must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are inheriting old systems, fixing bugs in feared code, or planning modernisation without a rewrite fantasy. A careful run:

1. Map entry points, data flows and who depends on what before changing..
2. Characterisation tests around the area you must touch..
3. Strangle fig: new capability beside old, migrate traffic gradually..
4. Document surprises as you find them for the next person..
5. Budget modernisation as risk reduction with measurable payoff..

The output is the legacy-code result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: rewrites underestimate hidden behaviour every time.
- Ignoring this rule: the original authors had constraints you cannot see.
- Ignoring this rule: teach the reflex: map, characterise, strangle gradually.

## Finish checklist

- [ ] Map entry points, data flows and who depends on what before changing
- [ ] Characterisation tests around the area you must touch
- [ ] Strangle fig: new capability beside old, migrate traffic gradually
- [ ] Document surprises as you find them for the next person
- [ ] Budget modernisation as risk reduction with measurable payoff
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 5. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Checklist items to pass: 8. Description length: 426 characters, written to trigger this skill and not its neighbours.

Plain rule for legacy code: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Work safely in legacy codebases.

Start here: Map entry points, data flows and who depends on what before changing.

You need before starting: the actual legacy code request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the legacy code work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Map entry points, data flows and who depends on what before changing | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Budget modernisation as risk reduction with measurable payoff | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (map entry points, data flows and who depends on what before changing.) because the output already looks finished.
- Rushing past step 2 (characterisation tests around the area you must touch.) because the output already looks finished.
- Rushing past step 3 (strangle fig: new capability beside old, migrate traffic gradually.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For legacy-code, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (map entry points, data flows and who depends on what before changing), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches legacy code and anyone else sees the result, no. For a private draft nobody will act on, do step one (map entry points, data flows and who depends on what before changing) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For legacy-code, the risky gap is usually: rewrites underestimate hidden behaviour every time.

**How do I know it worked?** The last step is done and evidenced: budget modernisation as risk reduction with measurable payoff. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use legacy-code when the request sounds like: "this work comes up", "help me with legacy code", or any task where skipping map entry points, data flows and who depends on what before changing would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For legacy-code, the evidence must cover the final step: budget modernisation as risk reduction with measurable payoff.

## Before and after

Before: map entry points, data flows and who depends on what before changing skipped, output looks finished, mistakes surface late.
After legacy-code: budget modernisation as risk reduction with measurable payoff is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair legacy-code with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
