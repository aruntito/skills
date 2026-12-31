---
name: design-system
description: "Build a design system with tokens and shared components. Use when UI looks inconsistent across pages, starting a product UI, or fixing theme and branding drift. Covers tokens first; one shared header, footer, button, card, form set; light and dark from the same tokens; document usage with do and do-not examples beside each component. For anyone doing design system with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.9.0"
---

# Design System

Page-by-page fixes guarantee drift. Systems make consistency the default.

## The method

1. Tokens first: colour, type, spacing, radius, motion as named variables.
2. One shared header, footer, button, card, form set; pages compose, never restyle.
3. Light and dark from the same tokens; theme state cached and identical everywhere.
4. Document usage with do and do-not examples beside each component.
5. Fix at the shared layer; audit every route after a system change.
6. Version the system; breaking token changes get migration notes.

## Rules

- Never substitute designed brand assets with generic recreations.
- Consistency is a feature users feel before they can name it.
- Teach the reflex: tokens, shared components, fix at the layer.

## Growth reflex

Tokens first: colour, type, spacing, radius, motion from one source. Components consume tokens, fix at shared layer, never page by page.

## When to use this

Use design-system when UI looks inconsistent across pages, starting a product UI, or fixing theme and branding drift. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Build a design system with tokens and shared components.

**Why:** Page-by-page fixes guarantee drift. Systems make consistency the default. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when UI looks inconsistent across pages, starting a product UI, or fixing theme and branding drift, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: Tokens first: colour, type, spacing, radius, motion as named variables. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when UI looks inconsistent across pages, starting a product UI, or fixing theme and branding drift. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** Proof is in the token file for colour, type, spacing, radius and motion, the one shared header, footer, button, card and form set, and the component docs with do and do not examples. It is judged across every route in light and dark mode after a system change, where theme state and brand assets stay identical instead of drifting page by page.

**Why yes:** Because never substitute designed brand assets with generic recreations, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A single throwaway mockup that will never become a product does not need tokens or versioned components. Patching a multi page product one screen at a time is false economy, because each local fix guarantees more drift and the inconsistency users feel before they can name it.

## Diagram

```mermaid
flowchart TD
    S0["Tokens first"] --> S1["One shared header footer button card form"] --> S2["Light and dark from the same tokens"] --> S3["Document usage with do and donot examples"] --> S4["Fix at the shared layer"] --> S5["Version the system"]
```

Read it top to bottom. Each box in design system must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are UI looks inconsistent across pages, starting a product UI, or fixing theme and branding drift. A careful run:

1. Tokens first: colour, type, spacing, radius, motion as named variables..
2. One shared header, footer, button, card, form set; pages compose, never restyle..
3. Light and dark from the same tokens; theme state cached and identical everywhere..
4. Document usage with do and do-not examples beside each component..
5. Fix at the shared layer; audit every route after a system change..
6. Version the system; breaking token changes get migration notes..

The output is the design-system result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: never substitute designed brand assets with generic recreations.
- Ignoring this rule: consistency is a feature users feel before they can name it.
- Ignoring this rule: teach the reflex: tokens, shared components, fix at the layer.

## Finish checklist

- [ ] Tokens first: colour, type, spacing, radius, motion as named variables
- [ ] One shared header, footer, button, card, form set; pages compose, never restyle
- [ ] Light and dark from the same tokens; theme state cached and identical everywhere
- [ ] Document usage with do and do-not examples beside each component
- [ ] Fix at the shared layer; audit every route after a system change
- [ ] Version the system; breaking token changes get migration notes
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

Checklist items to pass: 9. Description length: 414 characters, written to trigger this skill and not its neighbours.

Plain rule for design system: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Build a design system with tokens and shared components.

Start here: Tokens first: colour, type, spacing, radius, motion as named variables.

You need before starting: the actual design system request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the design system work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Tokens first: colour, type, spacing, radius, motion as named variables | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Version the system; breaking token changes get migration notes | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (tokens first: colour, type, spacing, radius, motion as named variables.) because the output already looks finished.
- Rushing past step 2 (one shared header, footer, button, card, form set; pages compose, never restyle.) because the output already looks finished.
- Rushing past step 3 (light and dark from the same tokens; theme state cached and identical everywhere.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For design-system, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (tokens first: colour, type, spacing, radius, motion as named variables), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches design system and anyone else sees the result, no. For a private draft nobody will act on, do step one (tokens first: colour, type, spacing, radius, motion as named variables) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For design-system, the risky gap is usually: never substitute designed brand assets with generic recreations.

**How do I know it worked?** The last step is done and evidenced: version the system; breaking token changes get migration notes. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use design-system when the request sounds like: "this work comes up", "help me with design system", or any task where skipping tokens first: colour, type, spacing, radius, motion as named variables would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For design-system, the evidence must cover the final step: version the system; breaking token changes get migration notes.

## Before and after

Before: tokens first: colour, type, spacing, radius, motion as named variables skipped, output looks finished, mistakes surface late.
After design-system: version the system; breaking token changes get migration notes is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair design-system with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
