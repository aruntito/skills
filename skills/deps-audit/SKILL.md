---
name: deps-audit
description: Audit dependencies and supply chain risk before they audit you. Use when adding packages, updating libraries, reviewing lockfiles, or after a vulnerability disclosure. Covers: prefer fewer, maintained dependencies; pin versions with a lockfile; run vulnerability scanning in CI; check new packages. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Dependency Audit

Your code is a fraction of what you ship. The rest is other people's code, updating on their schedule.

## The method

1. Prefer fewer, maintained dependencies; every package is attack surface and maintenance.
2. Pin versions with a lockfile; review updates like code, changelogs first.
3. Run vulnerability scanning in CI; fix criticals on a clock, not someday.
4. Check new packages: maintainer, downloads, last release, install scripts, licence.
5. Remove unused dependencies; dead packages still carry live CVEs.
6. Know your transitive tree; the riskiest code is the code you never chose directly.

## Rules

- A package with install scripts runs code on your machine by design. Read before trusting.
- Updating everything blindly and never updating are both failures.
- Teach the reflex: fewer deps, pinned, scanned, reviewed.
