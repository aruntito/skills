---
name: fast-by-default
description: Make websites and apps fast by default instead of optimising later. Use when building pages, adding images or scripts, or when load time and Core Web Vitals are hurting users and ranking.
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
