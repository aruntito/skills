---
name: ui-states
description: Design every interface state, not just the happy path. Use when building frontend screens, forms, lists, dashboards or any UI that loads data, can be empty, or can fail. Covers: Loading; Empty; Error; Partial. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Ui States

Every screen has more states than the one in the design file. Users meet the others first.

## The method

1. **Loading:** skeleton or progress that matches the layout, no layout jump when data lands.
2. **Empty:** explain why it is empty and give the one action that fills it. Never a blank box.
3. **Error:** plain words what failed, what is safe, and a retry that actually retries.
4. **Partial:** show what loaded, mark what did not, never fake completeness.
5. **Success:** confirm what happened in the place the user is looking.
6. **Disabled and permission states:** say why, and what unlocks it.

## Rules

- A screen is not done until loading, empty, error and success all render deliberately.
- Never show a spinner forever; every wait needs a timeout and an exit.
- Teach the reflex: happy path is one state of six.
