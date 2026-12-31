---
name: deps-audit
description: "Audit dependencies and supply chain risk before they audit you. Use when adding packages, updating libraries, reviewing lockfiles, or after a vulnerability disclosure. Covers prefer fewer, maintained dependencies; pin versions with a lockfile; run vulnerability scanning in CI; check new packages. For anyone doing deps audit with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.7.0"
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

## Security reflex

Fewer dependencies, each one maintained and reviewed. Pin with a lockfile, scan in CI, treat a new package as new attack surface.

## When to use this

Use deps-audit when adding packages, updating libraries, reviewing lockfiles, or after a vulnerability disclosure. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Audit dependencies and supply chain risk before they audit you.

**Why:** Your code is a fraction of what you ship. The rest is other people's code, updating on their schedule. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when adding packages, updating libraries, reviewing lockfiles, or after a vulnerability disclosure, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: Prefer fewer, maintained dependencies; every package is attack surface and maintenance. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when adding packages, updating libraries, reviewing lockfiles, or after a vulnerability disclosure. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** Judge it in the lockfile diff, the CI vulnerability scan, the changelog review and the package page showing maintainer, downloads, last release, install scripts and licence. The transitive tree matters as much as the direct list, because the riskiest code is often the package nobody chose on purpose.

**Why yes:** Because a package with install scripts runs code on your machine by design. Read before trusting, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** Trying a package in an isolated throwaway sandbox can be quick, provided nothing from it ships. Adding a dependency to production, or updating everything blindly after a vulnerability disclosure, is where shortening turns dangerous, since install scripts run code on your machine and dead packages still carry live CVEs.

## Diagram

```mermaid
flowchart TD
    S0["Prefer fewer maintained dependencies"] --> S1["Pin versions with a lockfile"] --> S2["Run vulnerability scanning in CI"] --> S3["Check new packages"] --> S4["Remove unused dependencies"] --> S5["Know your transitive tree"]
```

Read it top to bottom. Each box in deps audit must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are adding packages, updating libraries, reviewing lockfiles, or after a vulnerability disclosure. A careful run:

1. Prefer fewer, maintained dependencies; every package is attack surface and maintenance..
2. Pin versions with a lockfile; review updates like code, changelogs first..
3. Run vulnerability scanning in CI; fix criticals on a clock, not someday..
4. Check new packages: maintainer, downloads, last release, install scripts, licence..
5. Remove unused dependencies; dead packages still carry live CVEs..
6. Know your transitive tree; the riskiest code is the code you never chose directly..

The output is the deps-audit result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: a package with install scripts runs code on your machine by design. Read before trusting.
- Ignoring this rule: updating everything blindly and never updating are both failures.
- Ignoring this rule: teach the reflex: fewer deps, pinned, scanned, reviewed.

## Finish checklist

- [ ] Prefer fewer, maintained dependencies; every package is attack surface and maintenance
- [ ] Pin versions with a lockfile; review updates like code, changelogs first
- [ ] Run vulnerability scanning in CI; fix criticals on a clock, not someday
- [ ] Check new packages: maintainer, downloads, last release, install scripts, licence
- [ ] Remove unused dependencies; dead packages still carry live CVEs
- [ ] Know your transitive tree; the riskiest code is the code you never chose directly
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 6. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Checklist items to pass: 9. Description length: 373 characters, written to trigger this skill and not its neighbours.

Plain rule for deps audit: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Audit dependencies and supply chain risk before they audit you.

Start here: Prefer fewer, maintained dependencies; every package is attack surface and maintenance.

You need before starting: the actual deps audit request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the deps audit work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Prefer fewer, maintained dependencies; every package is attack surface and maintenance | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Know your transitive tree; the riskiest code is the code you never chose directly | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (prefer fewer, maintained dependencies; every package is attack surface and maintenance.) because the output already looks finished.
- Rushing past step 2 (pin versions with a lockfile; review updates like code, changelogs first.) because the output already looks finished.
- Rushing past step 3 (run vulnerability scanning in CI; fix criticals on a clock, not someday.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For deps-audit, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (prefer fewer, maintained dependencies; every package is attack surface and maintenance), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches deps audit and anyone else sees the result, no. For a private draft nobody will act on, do step one (prefer fewer, maintained dependencies; every package is attack surface and maintenance) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For deps-audit, the risky gap is usually: a package with install scripts runs code on your machine by design. Read before trusting.

**How do I know it worked?** The last step is done and evidenced: know your transitive tree; the riskiest code is the code you never chose directly. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use deps-audit when the request sounds like: "this work comes up", "help me with deps audit", or any task where skipping prefer fewer, maintained dependencies; every package is attack surface and maintenance would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For deps-audit, the evidence must cover the final step: know your transitive tree; the riskiest code is the code you never chose directly.

## Before and after

Before: prefer fewer, maintained dependencies; every package is attack surface and maintenance skipped, output looks finished, mistakes surface late.
After deps-audit: know your transitive tree; the riskiest code is the code you never chose directly is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair deps-audit with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
