---
name: design-system
description: Build a design system with tokens and shared components. Use when UI looks inconsistent across pages, starting a product UI, or fixing theme and branding drift. Covers: tokens first; one shared header, footer, button, card, form set; light and dark from the same tokens; document usage with do and do-not examples beside each component. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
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

## When to use this

Use design-system when when UI looks inconsistent across pages, starting a product UI, or fixing theme and branding drift. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Tokens first"] --> S1["One shared header footer button card form"] --> S2["Light and dark from the same tokens"] --> S3["Document usage with do and donot examples"] --> S4["Fix at the shared layer"] --> S5["Version the system"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Tokens first: colour, type, spacing, radius, motion as named variables.
2. One shared header, footer, button, card, form set; pages compose, never restyle.
3. Light and dark from the same tokens; theme state cached and identical everywhere.
4. Document usage with do and do-not examples beside each component.
5. Fix at the shared layer; audit every route after a system change.
6. Version the system; breaking token changes get migration notes.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Never substitute designed brand assets with generic recreations.
- Consistency is a feature users feel before they can name it.
- Teach the reflex: tokens, shared components, fix at the layer.

## Finish checklist

- [ ] Tokens first
- [ ] One shared header footer button card form
- [ ] Light and dark from the same tokens
- [ ] Document usage with do and donot examples
- [ ] Fix at the shared layer
- [ ] Version the system
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
