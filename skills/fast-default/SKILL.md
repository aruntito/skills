---
name: fast-default
description: Make websites and apps fast by default instead of optimising later. Use when building pages, adding images or scripts, or when load time and Core Web Vitals are hurting users and ranking. Covers: Ship less; compress and size images for their display size; cache static assets hard, version file names, keep HTML fresh; render the main content first. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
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

## When to use this

Use fast-default when when building pages, adding images or scripts, or when load time and Core Web Vitals are hurting users and ranking. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Ship less"] --> S1["Compress and size images for their display"] --> S2["Cache static assets hard version file name"] --> S3["Render the main content first"] --> S4["Measure on a midrange phone on real networ"] --> S5["Set a budget and check it in CI"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. **Ship less:** every script, font and image must earn its bytes.
2. Compress and size images for their display size; lazy-load below the fold.
3. Cache static assets hard, version file names, keep HTML fresh.
4. Render the main content first; defer everything the first screen does not need.
5. Measure on a mid-range phone on real network, not your desk machine.
6. Set a budget and check it in CI; regressions need a named reason.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- A fast page on fibre can be unusable on the connection your users have.
- Third-party scripts are other people's performance decisions in your page.
- Teach the reflex: less shipped, measured on real devices.

## Finish checklist

- [ ] Ship less
- [ ] Compress and size images for their display
- [ ] Cache static assets hard version file name
- [ ] Render the main content first
- [ ] Measure on a midrange phone on real networ
- [ ] Set a budget and check it in CI
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
