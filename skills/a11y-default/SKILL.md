---
name: a11y-default
description: "Build accessible interfaces from the start. Use when creating UI, forms, content or documents, checking contrast, keyboard use, labels and screen-reader behaviour. Covers Semantic HTML first; every input has a visible label; contrast passes WCAG AA; Full keyboard path. For anyone doing a11y default with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.5.0"
---

# Accessible By Default

Accessibility retrofitted is expensive. Accessibility by default is mostly just correct markup.

## The method

1. **Semantic HTML first:** buttons are buttons, links are links, headings in order.
2. Every input has a visible label; errors are text, not colour alone.
3. Contrast passes WCAG AA; focus is visible and order makes sense.
4. **Full keyboard path:** everything reachable, operable and escapable without a mouse.
5. Alt text describes purpose; decorative images are marked decorative.
6. Touch targets at least 44px; text survives 200 percent zoom.

## Rules

- Test with keyboard only and a screen reader pass before calling UI done.
- Accessibility and SEO read the same structure; both win.
- Teach the reflex: semantics, labels, contrast, keyboard.

## Craft reflex

Keyboard, focus, labels, contrast, touch targets and reduced motion by default. Accessibility is correctness, not a later pass.

## When to use this

Use a11y-default when creating UI, forms, content or documents, checking contrast, keyboard use, labels and screen-reader behaviour. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Build accessible interfaces from the start.

**Why:** Accessibility retrofitted is expensive. Accessibility by default is mostly just correct markup. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when creating UI, forms, content or documents, checking contrast, keyboard use, labels and screen-reader behaviour, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: **Semantic HTML first:** buttons are buttons, links are links, headings in order. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when creating UI, forms, content or documents, checking contrast, keyboard use, labels and screen-reader behaviour. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** In the rendered page or document itself, judged by tabbing through it with no mouse, listening to the screen reader order, and checking labels, focus rings and contrast where a user actually meets them. Keep the proof beside the work: semantic markup in the component, alt text decisions in the content, and keyboard or zoom checks noted on the pull request or handover.

**Why yes:** Because test with keyboard only and a screen reader pass before calling UI done, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A throwaway internal mockup that will never ship can skip the full screen reader pass. Shortening it on a signup form, checkout, public document or anything people must use to get work done is false economy, because the retrofit costs more and the people locked out rarely complain, they just leave.

## Diagram

```mermaid
flowchart TD
    S0["Semantic HTML first"] --> S1["Every input has a visible label"] --> S2["Contrast passes WCAG AA"] --> S3["Full keyboard path"] --> S4["Alt text describes purpose"] --> S5["Touch targets at least 44px"]
```

Read it top to bottom. Each box in a11y default must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are creating UI, forms, content or documents, checking contrast, keyboard use, labels and screen-reader behaviour. A careful run:

1. **Semantic HTML first:** buttons are buttons, links are links, headings in order..
2. Every input has a visible label; errors are text, not colour alone..
3. Contrast passes WCAG AA; focus is visible and order makes sense..
4. **Full keyboard path:** everything reachable, operable and escapable without a mouse..
5. Alt text describes purpose; decorative images are marked decorative..
6. Touch targets at least 44px; text survives 200 percent zoom..

The output is the a11y-default result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: test with keyboard only and a screen reader pass before calling UI done.
- Ignoring this rule: accessibility and SEO read the same structure; both win.
- Ignoring this rule: teach the reflex: semantics, labels, contrast, keyboard.

## Finish checklist

- [ ] **Semantic HTML first:** buttons are buttons, links are links, headings in order
- [ ] Every input has a visible label; errors are text, not colour alone
- [ ] Contrast passes WCAG AA; focus is visible and order makes sense
- [ ] **Full keyboard path:** everything reachable, operable and escapable without a mouse
- [ ] Alt text describes purpose; decorative images are marked decorative
- [ ] Touch targets at least 44px; text survives 200 percent zoom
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

Checklist items to pass: 9. Description length: 347 characters, written to trigger this skill and not its neighbours.

Plain rule for a11y default: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Build accessible interfaces from the start.

Start here: **Semantic HTML first:** buttons are buttons, links are links, headings in order.

You need before starting: the actual a11y default request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the a11y default work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: **Semantic HTML first:** buttons are buttons, links are links, headings in order | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Touch targets at least 44px; text survives 200 percent zoom | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (**Semantic HTML first:** buttons are buttons, links are links, headings in order.) because the output already looks finished.
- Rushing past step 2 (every input has a visible label; errors are text, not colour alone.) because the output already looks finished.
- Rushing past step 3 (contrast passes WCAG AA; focus is visible and order makes sense.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For a11y-default, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (**Semantic HTML first:** buttons are buttons, links are links, headings in order), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches a11y default and anyone else sees the result, no. For a private draft nobody will act on, do step one (**Semantic HTML first:** buttons are buttons, links are links, headings in order) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For a11y-default, the risky gap is usually: test with keyboard only and a screen reader pass before calling UI done.

**How do I know it worked?** The last step is done and evidenced: touch targets at least 44px; text survives 200 percent zoom. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use a11y-default when the request sounds like: "this work comes up", "help me with a11y default", or any task where skipping **Semantic HTML first:** buttons are buttons, links are links, headings in order would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For a11y-default, the evidence must cover the final step: touch targets at least 44px; text survives 200 percent zoom.

## Before and after

Before: **Semantic HTML first:** buttons are buttons, links are links, headings in order skipped, output looks finished, mistakes surface late.
After a11y-default: touch targets at least 44px; text survives 200 percent zoom is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair a11y-default with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
