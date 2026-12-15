---
name: ship-verified
description: Verify a code release end to end before claiming it shipped. Use for pull request review or merge, branch consolidation, database migrations, coding-agent handovers and production deploys, and to check another agent's "done" report against source, CI and the live system. Covers: . For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Verified Release Work

Merged is not deployed. A success screen is not proof. An agent report is a claim to verify, not a result.

Work gate by gate. A gate passes only on evidence you checked yourself, for the exact commit, environment and moment in question. Evidence expires when the head commit, config or environment changes after you checked it.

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

## When to use this

Use ship-verified when for pull request review or merge, branch consolidation, database migrations, coding-agent handovers and production deploys, and to check another agent's "done" report against source, CI and the live system. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Verify a code release end to end before claiming it shipped.

**Why:** Merged is not deployed. A success screen is not proof. An agent report is a claim to verify, not a result. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Founders, builders, creators, freelancers and teams using an AI agent for this work, and the AI itself, which needs explicit guardrails instead of vibes. Beginners get a safe default path; experienced operators get a checklist that catches the step they would have skipped under time pressure.

**How:** Follow the method in order: . Each step produces evidence for the next; skipping a step is a decision that must be named, not an accident.

**When:** Use it when for pull request review or merge, branch consolidation, database migrations, coding-agent handovers and production deploys, and to check another agent's "done" report against source, CI and the live system. Earlier is cheaper: most corrections in this area cost ten times more after launch, sending, merging or publishing.

**Where:** In the repo, document, thread or product surface where the work actually lives, so the next person or agent finds the evidence in context, not in a chat that scrolls away.

**Why yes:** Because the cost is minutes of structure and the payoff is fewer reworks, fewer broken promises, and results another person can verify without trusting your memory.

**Why not:** Do not apply it mechanically to trivial, reversible, low-stakes tasks where the overhead exceeds the risk, and do not let the checklist replace judgement: if reality contradicts the method, name the contradiction, adapt, and record why.

## Diagram

```mermaid
flowchart TD
    
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:



The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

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


- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 0. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Illustrative chart, effort against rework. This is a shape to think with, not measured data:

```mermaid
xychart-beta
    title "Structure early vs rework late (illustrative)"
    x-axis ["Skip steps", "Some steps", "Full method"]
    y-axis "Relative cost" 0 --> 10
    bar [9, 5, 2]
```

Plain rule: spend the small cost early, in the open, where it is cheap. Late fixes are private, rushed and expensive.

## Quick start

In one line: Verify a code release end to end before claiming it shipped.

Start here: 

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

- State what is being verified, in which repository and environment, and what "done" would have to mean.
- Default to read-only. Merges, deploys, production migrations, rollbacks, branch deletion, force-pushes, secret rotation and production data changes each need the owner's explicit go for that exact step, unless it was already given.
- Do not use this skill for routine local edits, formatting, or writing release notes. It is for the path from claimed-done to proven-live.

## If it goes wrong

Stop. Say what happened, what it affected, and what is still true. Fix the smallest cause first, verify again, and write the lesson into the checklist so the same failure cannot repeat quietly. Hiding a mistake costs more than the mistake.

## Questions people ask

**Is this overkill for small work?** For tiny reversible work, use the short version: first step, last check, done. For anything public, paid, sent in your name or hard to undo, use the full method.

**What if a step cannot be done?** Name it, say why, and get a decision. A named gap is manageable. A hidden gap is a future incident.

**How do I know it worked?** The finish checklist is complete and the live result matches the original request. Effort is not evidence.

## Related skills

Start with brief-first when the request is vague, think-first before acting, and verify-first before claiming anything is done. Then use the specialist skill for the task itself.
