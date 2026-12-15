---
name: clean-commits
description: Make git history readable and safe to review. Use when committing, branching, opening pull requests, or untangling messy history before merge. Covers: one logical change per commit; never commit secrets, generated junk or unrelated formatting sweeps; branch names say the work; review your own diff before asking anyone else to. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Clean Commits

History is documentation that cannot drift from the code. Messy history is a tax on every future reader.

## The method

1. One logical change per commit; the message says why, not just what.
2. Never commit secrets, generated junk or unrelated formatting sweeps.
3. Branch names say the work; pull requests explain context, evidence and risk.
4. Review your own diff before asking anyone else to.
5. Force-push only your own unshared branches, never shared history.
6. Merged is not deployed; say which state you actually verified.

## Rules

- If a commit message needs 'and', it is probably two commits.
- Small diffs get real reviews; giant diffs get rubber stamps.
- Teach the reflex: one change, clear why, self-reviewed diff.
