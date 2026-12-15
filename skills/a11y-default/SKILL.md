---
name: a11y-default
description: Build accessible interfaces from the start. Use when creating UI, forms, content or documents, checking contrast, keyboard use, labels and screen-reader behaviour. Covers: Semantic HTML first; every input has a visible label; contrast passes WCAG AA; Full keyboard path. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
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

## When to use this

Use a11y-default when when creating UI, forms, content or documents, checking contrast, keyboard use, labels and screen-reader behaviour. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Semantic HTML first"] --> S1["Every input has a visible label"] --> S2["Contrast passes WCAG AA"] --> S3["Full keyboard path"] --> S4["Alt text describes purpose"] --> S5["Touch targets at least 44px"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. **Semantic HTML first:** buttons are buttons, links are links, headings in order.
2. Every input has a visible label; errors are text, not colour alone.
3. Contrast passes WCAG AA; focus is visible and order makes sense.
4. **Full keyboard path:** everything reachable, operable and escapable without a mouse.
5. Alt text describes purpose; decorative images are marked decorative.
6. Touch targets at least 44px; text survives 200 percent zoom.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Test with keyboard only and a screen reader pass before calling UI done.
- Accessibility and SEO read the same structure; both win.
- Teach the reflex: semantics, labels, contrast, keyboard.

## Finish checklist

- [ ] Semantic HTML first
- [ ] Every input has a visible label
- [ ] Contrast passes WCAG AA
- [ ] Full keyboard path
- [ ] Alt text describes purpose
- [ ] Touch targets at least 44px
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
