---
name: fix-system
description: Fix UI, design and branding at the shared system layer instead of page by page. Use when pages look inconsistent, theme or branding differs across screens, a header or component behaves differently per page, or an AI keeps patching individual pages. Covers: Name the system; Audit every surface; Fix in the shared layer; Never substitute brand assets.** Use the owner's designed logo,. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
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

## When to use this

Use fix-system when when pages look inconsistent, theme or branding differs across screens, a header or component behaves differently per page, or an AI keeps patching individual pages. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Fix UI, design and branding at the shared system layer instead of page by page.

**Why:** Inconsistent screens are a system bug wearing page costumes. Patching pages one by one guarantees the next page breaks again. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Founders, builders, creators, freelancers and teams using an AI agent for this work, and the AI itself, which needs explicit guardrails instead of vibes. Beginners get a safe default path; experienced operators get a checklist that catches the step they would have skipped under time pressure.

**How:** Follow the method in order: **Name the system; **Audit every surface; **Fix in the shared layer; **Never substitute brand assets.** Use the owner's designed logo, icons and fonts as provided. A redrawn approximation is a regression, not a fix; **Make it configurable; **Verify rendered, everywhere; **Name the system; **Audit every surface; **Fix in the shared layer; **Never substitute brand assets.** Use the owner's designed logo, icons and fonts as provided. A redrawn approximation is a regression, not a fix; **Make it configurable; **Verify rendered, everywhere. Each step produces evidence for the next; skipping a step is a decision that must be named, not an accident.

**When:** Use it when when pages look inconsistent, theme or branding differs across screens, a header or component behaves differently per page, or an AI keeps patching individual pages. Earlier is cheaper: most corrections in this area cost ten times more after launch, sending, merging or publishing.

**Where:** In the repo, document, thread or product surface where the work actually lives, so the next person or agent finds the evidence in context, not in a chat that scrolls away.

**Why yes:** Because the cost is minutes of structure and the payoff is fewer reworks, fewer broken promises, and results another person can verify without trusting your memory.

**Why not:** Do not apply it mechanically to trivial, reversible, low-stakes tasks where the overhead exceeds the risk, and do not let the checklist replace judgement: if reality contradicts the method, name the contradiction, adapt, and record why.

## Diagram

```mermaid
flowchart TD
    S0["Name the system"] --> S1["Audit every surface"] --> S2["Fix in the shared layer"] --> S3["Never substitute brand assets Use the owne"] --> S4["Make it configurable"] --> S5["Verify rendered everywhere"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. **Name the system:** design tokens, shared layout, components, theme state, brand assets. One source for each.
2. **Audit every surface:** all routes, desktop and mobile, signed in and out, light and dark. List each inconsistency with its route; do not sample three pages and declare consistency.
3. **Fix in the shared layer:** token, component or layout change that fixes every page at once. Page-level overrides are a smell; justify each one or remove it.
4. **Never substitute brand assets.** Use the owner's designed logo, icons and fonts as provided. A redrawn approximation is a regression, not a fix.
5. **Make it configurable:** business-facing values (name, links, prices, toggles) come from settings, not hardcoded strings scattered across pages.
6. **Verify rendered, everywhere:** re-audit the same route list after the fix and report any route still differing by name.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Consistency is proven by the full route list, not by the pages you happened to open.
- If two pages disagree, the shared layer is wrong until proven otherwise.
- Teach the reflex in one line: one system, every surface, verified rendered.

## Finish checklist

- [ ] Name the system
- [ ] Audit every surface
- [ ] Fix in the shared layer
- [ ] Never substitute brand assets Use the owne
- [ ] Make it configurable
- [ ] Verify rendered everywhere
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

In one line: Fix UI, design and branding at the shared system layer instead of page by page.

Start here: **Name the system:** design tokens, shared layout, components, theme state, brand assets. One source for each.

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

- Consistency is proven by the full route list, not by the pages you happened to open.
- If two pages disagree, the shared layer is wrong until proven otherwise.
- Teach the reflex in one line: one system, every surface, verified rendered.

## If it goes wrong

Stop. Say what happened, what it affected, and what is still true. Fix the smallest cause first, verify again, and write the lesson into the checklist so the same failure cannot repeat quietly. Hiding a mistake costs more than the mistake.

## Questions people ask

**Is this overkill for small work?** For tiny reversible work, use the short version: first step, last check, done. For anything public, paid, sent in your name or hard to undo, use the full method.

**What if a step cannot be done?** Name it, say why, and get a decision. A named gap is manageable. A hidden gap is a future incident.

**How do I know it worked?** The finish checklist is complete and the live result matches the original request. Effort is not evidence.

## Related skills

Start with brief-first when the request is vague, think-first before acting, and verify-first before claiming anything is done. Then use the specialist skill for the task itself.
