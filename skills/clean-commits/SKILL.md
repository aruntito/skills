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

## When to use this

Use clean-commits when when committing, branching, opening pull requests, or untangling messy history before merge. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["One logical change per commit"] --> S1["Never commit secrets generated junk or unr"] --> S2["Branch names say the work"] --> S3["Review your own diff before asking anyone"] --> S4["Forcepush only your own unshared branches"] --> S5["Merged is not deployed"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. One logical change per commit; the message says why, not just what.
2. Never commit secrets, generated junk or unrelated formatting sweeps.
3. Branch names say the work; pull requests explain context, evidence and risk.
4. Review your own diff before asking anyone else to.
5. Force-push only your own unshared branches, never shared history.
6. Merged is not deployed; say which state you actually verified.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- If a commit message needs 'and', it is probably two commits.
- Small diffs get real reviews; giant diffs get rubber stamps.
- Teach the reflex: one change, clear why, self-reviewed diff.

## Finish checklist

- [ ] One logical change per commit
- [ ] Never commit secrets generated junk or unr
- [ ] Branch names say the work
- [ ] Review your own diff before asking anyone
- [ ] Forcepush only your own unshared branches
- [ ] Merged is not deployed
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
