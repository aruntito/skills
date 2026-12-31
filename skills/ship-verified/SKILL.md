---
name: ship-verified
description: "Verify a code release end to end before claiming it shipped. Use for pull request review or merge, branch consolidation, database migrations, coding-agent handovers and production deploys, and to check another agent's \"done\" report against source, CI and the live system. Covers source of truth first; CI on exact head; proven deploy route; live result verified. For anyone doing ship verified with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.4.0"
---

# Verified Release Work

Merged is not deployed. A success screen is not proof. An agent report is a claim to verify, not a result.

Work gate by gate. A gate passes only on evidence you checked yourself, for the exact commit, environment and moment in question. Evidence expires when the head commit, config or environment changes after you checked it.

## The method

1. Gate 0: state scope, repository, environment and authority for each exact step.
2. Gate 1: prove the source of truth from the remote branch, head commit and open pull requests.
3. Gate 2: fix consistency at the shared layer and audit every route.
4. Gate 3: prove CI ran and passed on the exact head commit.
5. Gate 4: deploy only through the proven route, with backup and rollback shown first.
6. Gate 5: verify the rendered live result and the deployed version.

## Gate 0: Scope and authority

- State what is being verified, in which repository and environment, and what "done" would have to mean.
- Default to read-only. Merges, deploys, production migrations, rollbacks, branch deletion, force-pushes, secret rotation and production data changes each need the owner's explicit go for that exact step, unless it was already given.
- Do not use this skill for routine local edits, formatting, or writing release notes. It is for the path from claimed-done to proven-live.
- Never print, commit or paste secret values into a report. Name the secret and whether it worked, nothing more.

## Gate 1: Prove the source of truth

- Read the current branch, head commit, open pull requests and working tree state from the remote host before judging any report about them. A local checkout can be stale, dirty or on the wrong branch.
- Turn every load-bearing claim in a report into a checkable item: claim, where it should be visible, what you actually saw. Drop claims with no evidence instead of repeating them.
- Verify current hosting and the deploy trigger before raising a stale config file as a blocker. A leftover file only matters if a live system still reads it.
- Compare parallel branches three ways against the target branch before merging or deleting one. Port only genuinely new changes; drop anything that would regress the target. Cherry-pick the few new changes from a stale branch instead of merging it whole.
- Separate source files from generated output, backups and tool history when a diff is huge. Judge the change on the source that remains.
- Read owner-provided sources before agent-created notes when briefing a coding agent or judging its work. The owner's words and decisions are the authority; prior assistant output is lower-weight context. Name both kinds in the handover so the next agent does not work only from files it wrote itself.
- Inventory the owner's designed assets, reference pages and exact sizes before branding work. Point the coding agent at those files and forbid recreating or substituting a wordmark, icon, favicon or other provided asset.

## Gate 2: Fix consistency at the shared layer

- Fix theme, wordmark, fonts, header, footer, motion and responsive rules in the shared layout or render path, never page by page. A page-level patch leaves the next route inconsistent and forces the owner to explain the same defect again.
- Trace every render path before claiming consistency, including early returns, cached or static output, sub-layouts and standalone tools or status pages. A shared injection that one path bypasses is not shared.
- Keep one cached theme state across the whole site, applied before paint. Navigating between pages must never flip light and dark mode or swap the wordmark variant on its own.
- Audit every route for the shared elements, not only the pages named in the report. Record pass and fail per route and name any still-broken page plainly.
- Check access rules route by route while auditing, such as a public support page beside a signed-in-only tickets page. Verify both the signed-out and signed-in view.

## Gate 3: Prove CI before merge

- Read the actual CI run for the exact head commit and confirm every suite started and finished. A green run that stops early, or a green run for an older commit, proves nothing about this code.
- Reproduce the CI sequence locally where possible, with a fresh database, the same order and a first run only. A passing rerun can hide state the first run created. Run the full sequence on a fresh database three times when a failure looks state-dependent.
- Check migrations for duplicate versions and confirm the runner executes each file instead of only recording its version.
- Search every test suite for hardcoded record IDs, shared fixture state and local socket assumptions when one suite fails on isolation or connection errors. The same pattern usually sits in a second suite.
- Report test counts per suite with the run reference, and name any suite that never ran. "Tests pass" without a count and a run reference is a claim, not evidence.

## Gate 4: Deploy through the proven route

- Commit and push to the repository first, then deploy from that commit through the configured Git integration. Do not deploy production from local files or chunked API uploads when a Git route exists.
- Prove the deploy trigger watches the branch being pushed and that the remote tree is complete. A clean local build does not prove the remote build has every file.
- Confirm the tree is clean and nothing the build needs is local-only before pushing. Over-deleted or untracked files break the remote build while local tests stay green.
- Before asking for the go, show the backup, the rollback path and the exact commit that will ship. Phase a production release as backup, migration, routing change, flip and live verification, with a stop after each phase, so a failure has a known point to roll back to.
- Never rotate or replace an encryption key on an external report's claim. Verify what the key protects first, because a fresh key can orphan stored credentials.

## Gate 5: Verify the live result

- Check the rendered signed-in experience after deploy, not only status codes. Look at styling, asset content types, light and dark modes and the exact control the change touched.
- Compare representative routes side by side on desktop and mobile before calling a build consistent. Check the same header size, wordmark, theme, font and footer on each, and follow navigation between pages to catch a theme or size change mid-session.
- Verify the deployed version or commit on the live system and record the rollback version beside it. If the live system cannot tell you what it is running, say so; that gap is a finding, not a detail.
- Probe the changed behaviour through its real entry point, not only a health endpoint. A service can be up and still be running the old code.
- State plainly what is verified, what is still agent-reported and what remains untested. Never claim a fix is live before this gate passes.

## Stop conditions

Stop and report, instead of pushing through, when:

- The head commit moved after CI ran, so the green run no longer covers the code.
- The deploy trigger, branch or environment cannot be proven.
- A migration has no tested rollback, or a backup cannot be confirmed.
- The live system reports a different commit or version than the one that was shipped.
- The next step is irreversible and the owner's go for that exact step is missing.

## Report

Lead with the bottom line, then evidence. Use [references/report-template.md](references/report-template.md) for the full format and a worked example.

- **Verdict:** verified, not verified, or blocked, in one line.
- **Verified:** what you checked against the repo, CI or live system, with commit and run references.
- **Agent-reported:** claims not yet independently checked, labelled as such.
- **Untested / broken:** named plainly, per route or suite.
- **Next / decision needed:** the exact step that needs the owner's go, with backup and rollback.

## Operator reflex

Merged is not deployed. Prove diff, tests, CI, backup, rollback and live result before calling shipped. Roll back immediately on live failure.

## When to use this

Use ship-verified when for pull request review or merge, branch consolidation, database migrations, coding-agent handovers and production deploys, and to check another agent's "done" report against source, CI and the live system. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Verify a code release end to end before claiming it shipped.

**Why:** Merged is not deployed. A success screen is not proof. An agent report is a claim to verify, not a result. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when for pull request review or merge, branch consolidation, database migrations, coding-agent handovers and production deploys, and to check another agent's "done" report against source, CI and the live system, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps above in order, starting with: gate 0: state scope, repository, environment and authority for each exact step. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when for pull request review or merge, branch consolidation, database migrations, coding-agent handovers and production deploys, and to check another agent's "done" report against source, CI and the live system. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** Evidence sits in the remote branch and head commit, the pull request diff, the CI run tied to that exact head, the deploy log from the proven route, and the rendered live site showing the deployed version. A local checkout, a success screen or another agent's report is a claim, not a location of proof.

**Why yes:** Because state what is being verified, in which repository and environment, and what "done" would have to mean, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** Routine local edits, formatting and release notes do not need the full gates. Shortening them for a merge, migration or production deploy is dangerous, because merged is not deployed and a stale green check says nothing about the commit actually going live.

## Diagram

```mermaid
flowchart TD
    S0["Gate 0: state scope, repository, environment and authority for each exact step"] --> S1["Gate 1: prove the source of truth from the remote branch, head commit and open pull requests"] --> S2["Gate 2: fix consistency at the shared layer and audit every route"] --> S3["Gate 3: prove CI ran and passed on the exact head commit"] --> S4["Gate 4: deploy only through the proven route, with backup and rollback shown first"] --> S5["Gate 5: verify the rendered live result and the deployed version"]
```

Read it top to bottom. Each box in ship verified must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are for pull request review or merge, branch consolidation, database migrations, coding-agent handovers and production deploys, and to check another agent's "done" report against source, CI and the live system. A careful run:

1. Gate 0: state scope, repository, environment and authority for each exact step..
2. Gate 1: prove the source of truth from the remote branch, head commit and open pull requests..
3. Gate 2: fix consistency at the shared layer and audit every route..
4. Gate 3: prove CI ran and passed on the exact head commit..
5. Gate 4: deploy only through the proven route, with backup and rollback shown first..
6. Gate 5: verify the rendered live result and the deployed version..

The output is the ship-verified result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- State what is being verified, in which repository and environment, and what "done" would have to mean.
- Default to read-only. Merges, deploys, production migrations, rollbacks, branch deletion, force-pushes, secret rotation and production data changes each need the owner's explicit go for that exact step, unless it was already given.
- Do not use this skill for routine local edits, formatting, or writing release notes. It is for the path from claimed-done to proven-live.
- Never print, commit or paste secret values into a report. Name the secret and whether it worked, nothing more.
- Read the current branch, head commit, open pull requests and working tree state from the remote host before judging any report about them. A local checkout can be stale, dirty or on the wrong branch.
- Turn every load-bearing claim in a report into a checkable item: claim, where it should be visible, what you actually saw. Drop claims with no evidence instead of repeating them.
- Verify current hosting and the deploy trigger before raising a stale config file as a blocker. A leftover file only matters if a live system still reads it.
- Compare parallel branches three ways against the target branch before merging or deleting one. Port only genuinely new changes; drop anything that would regress the target. Cherry-pick the few new changes from a stale branch instead of merging it whole.
- Separate source files from generated output, backups and tool history when a diff is huge. Judge the change on the source that remains.
- Read owner-provided sources before agent-created notes when briefing a coding agent or judging its work. The owner's words and decisions are the authority; prior assistant output is lower-weight context. Name both kinds in the handover so the next agent does not work only from files it wrote itself.
- Inventory the owner's designed assets, reference pages and exact sizes before branding work. Point the coding agent at those files and forbid recreating or substituting a wordmark, icon, favicon or other provided asset.
- Fix theme, wordmark, fonts, header, footer, motion and responsive rules in the shared layout or render path, never page by page. A page-level patch leaves the next route inconsistent and forces the owner to explain the same defect again.
- Trace every render path before claiming consistency, including early returns, cached or static output, sub-layouts and standalone tools or status pages. A shared injection that one path bypasses is not shared.
- Keep one cached theme state across the whole site, applied before paint. Navigating between pages must never flip light and dark mode or swap the wordmark variant on its own.
- Audit every route for the shared elements, not only the pages named in the report. Record pass and fail per route and name any still-broken page plainly.
- Check access rules route by route while auditing, such as a public support page beside a signed-in-only tickets page. Verify both the signed-out and signed-in view.
- Read the actual CI run for the exact head commit and confirm every suite started and finished. A green run that stops early, or a green run for an older commit, proves nothing about this code.
- Reproduce the CI sequence locally where possible, with a fresh database, the same order and a first run only. A passing rerun can hide state the first run created. Run the full sequence on a fresh database three times when a failure looks state-dependent.
- Check migrations for duplicate versions and confirm the runner executes each file instead of only recording its version.
- Search every test suite for hardcoded record IDs, shared fixture state and local socket assumptions when one suite fails on isolation or connection errors. The same pattern usually sits in a second suite.
- Report test counts per suite with the run reference, and name any suite that never ran. "Tests pass" without a count and a run reference is a claim, not evidence.
- Commit and push to the repository first, then deploy from that commit through the configured Git integration. Do not deploy production from local files or chunked API uploads when a Git route exists.
- Prove the deploy trigger watches the branch being pushed and that the remote tree is complete. A clean local build does not prove the remote build has every file.
- Confirm the tree is clean and nothing the build needs is local-only before pushing. Over-deleted or untracked files break the remote build while local tests stay green.
- Before asking for the go, show the backup, the rollback path and the exact commit that will ship. Phase a production release as backup, migration, routing change, flip and live verification, with a stop after each phase, so a failure has a known point to roll back to.
- Never rotate or replace an encryption key on an external report's claim. Verify what the key protects first, because a fresh key can orphan stored credentials.
- Check the rendered signed-in experience after deploy, not only status codes. Look at styling, asset content types, light and dark modes and the exact control the change touched.
- Compare representative routes side by side on desktop and mobile before calling a build consistent. Check the same header size, wordmark, theme, font and footer on each, and follow navigation between pages to catch a theme or size change mid-session.
- Verify the deployed version or commit on the live system and record the rollback version beside it. If the live system cannot tell you what it is running, say so; that gap is a finding, not a detail.
- Probe the changed behaviour through its real entry point, not only a health endpoint. A service can be up and still be running the old code.
- State plainly what is verified, what is still agent-reported and what remains untested. Never claim a fix is live before this gate passes.
- The head commit moved after CI ran, so the green run no longer covers the code.
- The deploy trigger, branch or environment cannot be proven.
- A migration has no tested rollback, or a backup cannot be confirmed.
- The live system reports a different commit or version than the one that was shipped.
- The next step is irreversible and the owner's go for that exact step is missing.
- **Verdict:** verified, not verified, or blocked, in one line.
- **Verified:** what you checked against the repo, CI or live system, with commit and run references.
- **Agent-reported:** claims not yet independently checked, labelled as such.
- **Untested / broken:** named plainly, per route or suite.
- **Next / decision needed:** the exact step that needs the owner's go, with backup and rollback.

## Finish checklist

- [ ] Gate 0: state scope, repository, environment and authority for each exact step
- [ ] Gate 1: prove the source of truth from the remote branch, head commit and open pull requests
- [ ] Gate 2: fix consistency at the shared layer and audit every route
- [ ] Gate 3: prove CI ran and passed on the exact head commit
- [ ] Gate 4: deploy only through the proven route, with backup and rollback shown first
- [ ] Gate 5: verify the rendered live result and the deployed version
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

Checklist items to pass: 9. Description length: 441 characters, written to trigger this skill and not its neighbours.

Plain rule for ship verified: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Verify a code release end to end before claiming it shipped.

Start here: Gate 0: state scope, repository, environment and authority for each exact step.

You need before starting: the actual ship verified request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the ship verified work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Gate 0: state scope, repository, environment and authority for each exact step | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Gate 5: verify the rendered live result and the deployed version | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (gate 0: state scope, repository, environment and authority for each exact step.) because the output already looks finished.
- Rushing past step 2 (gate 1: prove the source of truth from the remote branch, head commit and open pull requests.) because the output already looks finished.
- Rushing past step 3 (gate 2: fix consistency at the shared layer and audit every route.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For ship-verified, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (gate 0: state scope, repository, environment and authority for each exact step), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches ship verified and anyone else sees the result, no. For a private draft nobody will act on, do step one (gate 0: state scope, repository, environment and authority for each exact step) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For ship-verified, the risky gap is usually: state what is being verified, in which repository and environment, and what "done" would have to mean.

**How do I know it worked?** The last step is done and evidenced: gate 5: verify the rendered live result and the deployed version. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use ship-verified when the request sounds like: "this work comes up", "help me with ship verified", or any task where skipping gate 0: state scope, repository, environment and authority for each exact step would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For ship-verified, the evidence must cover the final step: gate 5: verify the rendered live result and the deployed version.

## Before and after

Before: gate 0: state scope, repository, environment and authority for each exact step skipped, output looks finished, mistakes surface late.
After ship-verified: gate 5: verify the rendered live result and the deployed version is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair ship-verified with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
