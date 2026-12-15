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
