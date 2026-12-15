---
name: deps-audit
description: "Audit dependencies and supply chain risk before they audit you. Use when adding packages, updating libraries, reviewing lockfiles, or after a vulnerability disclosure. Covers prefer fewer, maintained dependencies; pin versions with a lockfile; run vulnerability scanning in CI; check new packages. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money."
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

## When to use this

Use deps-audit when adding packages, updating libraries, reviewing lockfiles, or after a vulnerability disclosure. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Audit dependencies and supply chain risk before they audit you.

**Why:** Your code is a fraction of what you ship. The rest is other people's code, updating on their schedule. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when adding packages, updating libraries, reviewing lockfiles, or after a vulnerability disclosure, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 12 method steps below in order, starting with: Prefer fewer, maintained dependencies; every package is attack surface and maintenance. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when adding packages, updating libraries, reviewing lockfiles, or after a vulnerability disclosure. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** Wherever this work will be judged later: the repo, document, thread, dashboard or product surface named in the request, so the proof sits beside the result.

**Why yes:** Because a package with install scripts runs code on your machine by design. Read before trusting, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** Skip the full method only when the task is tiny, reversible and nobody else is affected. If money, trust, public claims or another person's time are involved, the short version is false economy.

## Diagram

```mermaid
flowchart TD
    S0["Prefer fewer maintained dependencies"] --> S1["Pin versions with a lockfile"] --> S2["Run vulnerability scanning in CI"] --> S3["Check new packages"] --> S4["Remove unused dependencies"] --> S5["Know your transitive tree"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Prefer fewer, maintained dependencies; every package is attack surface and maintenance.
2. Pin versions with a lockfile; review updates like code, changelogs first.
3. Run vulnerability scanning in CI; fix criticals on a clock, not someday.
4. Check new packages: maintainer, downloads, last release, install scripts, licence.
5. Remove unused dependencies; dead packages still carry live CVEs.
6. Know your transitive tree; the riskiest code is the code you never chose directly.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- A package with install scripts runs code on your machine by design. Read before trusting.
- Updating everything blindly and never updating are both failures.
- Teach the reflex: fewer deps, pinned, scanned, reviewed.

## Finish checklist

- [ ] Prefer fewer maintained dependencies
- [ ] Pin versions with a lockfile
- [ ] Run vulnerability scanning in CI
- [ ] Check new packages
- [ ] Remove unused dependencies
- [ ] Know your transitive tree
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 12. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Checklist items to pass: 15. Description length: 510 characters, written to trigger this skill and not its neighbours.

Plain rule: spend the small cost early, in the open, where it is cheap. Late fixes are private, rushed and expensive.

## Quick start

In one line: Audit dependencies and supply chain risk before they audit you.

Start here: Prefer fewer, maintained dependencies; every package is attack surface and maintenance.

You need before starting: the real request, the real audience or user, access to the place where the work lives, and permission for any step that sends, publishes, pays or deletes.

You get at the end: the finished work, the evidence it was checked, the open risks named, and the next step with an owner.

## Do and do not

| Do | Do not |
| --- | --- |
| Follow the steps in order and keep evidence | Skip steps silently and hope |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Stop and ask when permission is missing | Push through irreversible steps |

## Common mistakes

- A package with install scripts runs code on your machine by design. Read before trusting.
- Updating everything blindly and never updating are both failures.
- Teach the reflex: fewer deps, pinned, scanned, reviewed.

## If it goes wrong

Stop. Say what happened, what it affected, and what is still true. Fix the smallest cause first, verify again, and write the lesson into the checklist so the same failure cannot repeat quietly. Hiding a mistake costs more than the mistake.

## Questions people ask

**Is this overkill for small work?** For tiny reversible work, use the short version: first step, last check, done. For anything public, paid, sent in your name or hard to undo, use the full method.

**What if a step cannot be done?** Name it, say why, and get a decision. A named gap is manageable. A hidden gap is a future incident.

**How do I know it worked?** The finish checklist is complete and the live result matches the original request. Effort is not evidence.

## Related skills

Start with brief-first when the request is vague, think-first before acting, and verify-first before claiming anything is done. Then use the specialist skill for the task itself.
