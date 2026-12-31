---
name: fix-system
description: "Fix UI, design and branding at the shared system layer instead of page by page. Use when pages look inconsistent, theme or branding differs across screens, a header or component behaves differently per page, or an AI keeps patching individual pages. Covers Name the system; Audit every surface; Fix in the shared layer; Never substitute brand assets.** Use the owner's designed logo,. For anyone doing fix system with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.4.0"
---

# Fix The System, Not The Page

Inconsistent screens are a system bug wearing page costumes. Patching pages one by one guarantees the next page breaks again.

## The mistake this prevents

A wordmark that changes size per page, a theme that flips between screens, buttons styled five ways. Each page gets a local fix, the shared layer stays broken, and the product never feels like one product.

## The method

1. **Name the system:** design tokens, shared layout, components, theme state, brand assets. One source for each.
2. **Audit every surface:** all routes, desktop and mobile, signed in and out, light and dark. List each inconsistency with its route; do not sample three pages and declare consistency.
3. **Fix in the shared layer:** token, component or layout change that fixes every page at once. Page-level overrides are a smell; justify each one or remove it.
4. **Never substitute brand assets.** Use the owner's designed logo, icons and fonts as provided. A redrawn approximation is a regression, not a fix.
5. **Make it configurable:** business-facing values (name, links, prices, toggles) come from settings, not hardcoded strings scattered across pages.
6. **Verify rendered, everywhere:** re-audit the same route list after the fix and report any route still differing by name.

## Rules

- Consistency is proven by the full route list, not by the pages you happened to open.
- If two pages disagree, the shared layer is wrong until proven otherwise.
- Teach the reflex in one line: one system, every surface, verified rendered.

## Operator reflex

Fix at the shared layer, not page by page. One source of truth for theme, tokens, layout and behaviour, then verify every surface inherits it.

## When to use this

Use fix-system when pages look inconsistent, theme or branding differs across screens, a header or component behaves differently per page, or an AI keeps patching individual pages. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Fix UI, design and branding at the shared system layer instead of page by page.

**Why:** Inconsistent screens are a system bug wearing page costumes. Patching pages one by one guarantees the next page breaks again. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when pages look inconsistent, theme or branding differs across screens, a header or component behaves differently per page, or an AI keeps patching individual pages, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: **Name the system:** design tokens, shared layout, components, theme state, brand assets. One source for each. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when pages look inconsistent, theme or branding differs across screens, a header or component behaves differently per page, or an AI keeps patching individual pages. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** On every rendered route a user can actually open, desktop and mobile, signed in and out, light and dark, where the wordmark, theme, header and buttons either match or visibly do not. Proof lives in that full route list rechecked after the shared-layer change, plus the token, component and settings files that now hold the single source.

**Why yes:** Because consistency is proven by the full route list, not by the pages you happened to open, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A one-page patch is fine for a truly isolated typo or a throwaway prototype nobody will extend. Skipping the system audit on a live product is false economy, because each local override hides the broken token or component and guarantees the next new page inherits the inconsistency.

## Diagram

```mermaid
flowchart TD
    S0["Name the system"] --> S1["Audit every surface"] --> S2["Fix in the shared layer"] --> S3["Never substitute brand assets Use the owne"] --> S4["Make it configurable"] --> S5["Verify rendered everywhere"]
```

Read it top to bottom. Each box in fix system must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are pages look inconsistent, theme or branding differs across screens, a header or component behaves differently per page, or an AI keeps patching individual pages. A careful run:

1. **Name the system:** design tokens, shared layout, components, theme state, brand assets. One source for each..
2. **Audit every surface:** all routes, desktop and mobile, signed in and out, light and dark. List each inconsistency with its route; do not sample three pages and declare consistency..
3. **Fix in the shared layer:** token, component or layout change that fixes every page at once. Page-level overrides are a smell; justify each one or remove it..
4. **Never substitute brand assets.** Use the owner's designed logo, icons and fonts as provided. A redrawn approximation is a regression, not a fix..
5. **Make it configurable:** business-facing values (name, links, prices, toggles) come from settings, not hardcoded strings scattered across pages..
6. **Verify rendered, everywhere:** re-audit the same route list after the fix and report any route still differing by name..

The output is the fix-system result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: consistency is proven by the full route list, not by the pages you happened to open.
- Ignoring this rule: if two pages disagree, the shared layer is wrong until proven otherwise.
- Ignoring this rule: teach the reflex in one line: one system, every surface, verified rendered.

## Finish checklist

- [ ] **Name the system:** design tokens, shared layout, components, theme state, brand assets. One source for each
- [ ] **Audit every surface:** all routes, desktop and mobile, signed in and out, light and dark. List each inconsistency with its route; do not sample three pages and declare consistency
- [ ] **Fix in the shared layer:** token, component or layout change that fixes every page at once. Page-level overrides are a smell; justify each one or remove it
- [ ] **Never substitute brand assets.** Use the owner's designed logo, icons and fonts as provided. A redrawn approximation is a regression, not a fix
- [ ] **Make it configurable:** business-facing values (name, links, prices, toggles) come from settings, not hardcoded strings scattered across pages
- [ ] **Verify rendered, everywhere:** re-audit the same route list after the fix and report any route still differing by name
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

Checklist items to pass: 9. Description length: 460 characters, written to trigger this skill and not its neighbours.

Plain rule for fix system: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Fix UI, design and branding at the shared system layer instead of page by page.

Start here: **Name the system:** design tokens, shared layout, components, theme state, brand assets. One source for each.

You need before starting: the actual fix system request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the fix system work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: **Name the system:** design tokens, shared layout, components, theme state, brand assets. One source for each | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: **Verify rendered, everywhere:** re-audit the same route list after the fix and report any route still differing by name | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (**Name the system:** design tokens, shared layout, components, theme state, brand assets. One source for each.) because the output already looks finished.
- Rushing past step 2 (**Audit every surface:** all routes, desktop and mobile, signed in and out, light and dark. List each inconsistency with its route; do not sample three pages and declare consistency.) because the output already looks finished.
- Rushing past step 3 (**Fix in the shared layer:** token, component or layout change that fixes every page at once. Page-level overrides are a smell; justify each one or remove it.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For fix-system, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (**Name the system:** design tokens, shared layout, components, theme state, brand assets. One source for each), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches fix system and anyone else sees the result, no. For a private draft nobody will act on, do step one (**Name the system:** design tokens, shared layout, components, theme state, brand assets. One source for each) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For fix-system, the risky gap is usually: consistency is proven by the full route list, not by the pages you happened to open.

**How do I know it worked?** The last step is done and evidenced: **Verify rendered, everywhere:** re-audit the same route list after the fix and report any route still differing by name. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use fix-system when the request sounds like: "this work comes up", "help me with fix system", or any task where skipping **Name the system:** design tokens, shared layout, components, theme state, brand assets. One source for each would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For fix-system, the evidence must cover the final step: **Verify rendered, everywhere:** re-audit the same route list after the fix and report any route still differing by name.

## Before and after

Before: **Name the system:** design tokens, shared layout, components, theme state, brand assets. One source for each skipped, output looks finished, mistakes surface late.
After fix-system: **Verify rendered, everywhere:** re-audit the same route list after the fix and report any route still differing by name is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair fix-system with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
