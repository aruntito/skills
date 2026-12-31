---
name: account-truth
description: "Align profiles and track publishing or submission state across web platforms without overstating progress. Use for multi-platform profile updates, directory and editorial submissions, article publishing and account setup, when created, submitted, pending, scheduled, published and verified must stay separate. Covers state ledger per platform; evidence for every state change; never resubmit unverified work. For anyone doing account truth with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.4.0"
---

# Verified Web Account Work

Account created is not submitted. Submitted is not published. A success screen is not proof.

## The method

1. Confirm scope and authority: owner-controlled accounts only, exact copy approved before public or sensitive submission.
2. Preflight each platform: canonical source sheet, existing account, sign-in method, correct session and field limits.
3. Work one verified state at a time, keeping created, submitted, pending, scheduled, published and verified separate with evidence.
4. Report the full inventory by state, with public URL, reference number or confirmation time for every claim.

## Scope and authority

- Work only on accounts the owner controls or is authorised to manage. Never impersonate another person or organisation, create fake accounts, or misrepresent identity, history or eligibility on a form. If the only available options are false, stop and report that.
- Never ask the owner for an existing username or password. Use the platform's approved sign-in route. When account creation is authorised and registration is mandatory, use a unique generated password for that site through an approved secure route.
- Never bypass a human check, verification step or platform restriction, and never retry a step a platform has refused in order to get around the refusal. Name the blocker and the one action only the owner can take.
- Show exact copy, media, destination and timing for approval before a public claim, pitch, article or sensitive submission. Approval covers only the version the owner saw; a changed version needs fresh approval.
- Do not use this skill for social posts and captions governed by a publishing workflow, or for a single routine profile edit with no state to track.

## Preflight each platform

- Build one canonical source sheet from the owner's brief and current records before opening any platform. Keep display name, handle, headline, bio, location, links and asset files as separate fields, and note which facts are verified and which are not. Never invent achievements, metrics, dates or history to fill a field.
- Check whether an account already exists and which sign-in method it uses before asking for anything. Treat provider sign-in, magic link and passwordless accounts as distinct from password accounts.
- Confirm the correct browser session and account before editing. Stop and surface the mismatch when the signed-in identity, browser profile or account owner is not the one the task names.
- Check field length limits, image crop and overlap, scheduling controls, timezone handling, human checks and approval requirements on the first platform pass. Record a limit as a platform constraint instead of retrying the same input.
- Pilot the full flow on one platform first when sign-in method, field limits or scheduling behaviour are unknown. Apply the verified pattern to the rest of the queue.

## Work one verified state at a time

- Keep one browser task or session per platform thread and continue that same session for follow-up steps. Do not start a competing session for the same account.
- When a platform reports an owner change or a login step fails, stop retrying that step. Re-establish session and account identity first, then resume from the last verified state.
- Track account creation, submission, pending review, scheduling, publication and verified live state as separate states for every platform. Never merge them into one progress count. Use [references/state-ledger.md](references/state-ledger.md) for the ledger format.
- Treat a success screen as unconfirmed until a reference number, confirmation message, scheduled entry or public URL proves it. Read the result back from the platform or its confirmation channel.
- When a submission outcome is uncertain, check the account, inbox or public page before resubmitting. Record it as unconfirmed and name the date or signal that would justify one resubmit. Duplicate submissions damage credibility with editors and directories.
- For long-form publishing, confirm required length, platform-unique text, cover asset, audience and schedule timezone before drafting the queue. Verify each scheduled item in the platform's own list and keep refused schedule dates as drafts.
- For profile alignment, verify the public view after saving. Check display name against handle, headline truncation, link targets and banner and avatar overlap as a visitor sees them, not only in the edit form.
- Prepare copy and assets offline while a sign-in or human check is pending, so the blocked platform does not stall the whole queue.

## Report the full inventory

- When the owner asks where things stand, report a complete inventory across platforms. Separate live, scheduled, pending, unconfirmed, blocked and not started items, with counts per state.
- Label self-published work as self-published, and earned coverage only when an independent outlet published it. Never present pending review as acceptance, or syndication as editorial coverage.
- Record the evidence for each claimed state beside the item: public URL, reference number or confirmation time. Drop any claim that has no such evidence.
- Lead with the bottom line and the next owned action. Keep interim updates out of a run the owner asked to execute quietly, while still stopping for approval, a blocker or a stop instruction.
- Split a large queue by state rather than by platform when recovering from failures. Clear unconfirmed items before starting new submissions.

## Operator reflex

Keep created, submitted, published and verified as separate states with URL or confirmation proof for each. Never upgrade a state on a success screen alone.

## When to use this

Use account-truth when for multi-platform profile updates, directory and editorial submissions, article publishing and account setup, when created, submitted, pending, scheduled, published and verified must stay separate. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Align profiles and track publishing or submission state across web platforms without overstating progress.

**Why:** Account created is not submitted. Submitted is not published. A success screen is not proof. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when for multi-platform profile updates, directory and editorial submissions, article publishing and account setup, when created, submitted, pending, scheduled, published and verified must stay separate, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 4 method steps above in order, starting with: confirm scope and authority: owner-controlled accounts only, exact copy approved before public or sensitive submission. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when for multi-platform profile updates, directory and editorial submissions, article publishing and account setup, when created, submitted, pending, scheduled, published and verified must stay separate. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** In the state ledger kept beside the canonical source sheet, with each platform row carrying its public URL, reference number or confirmation time. The other half of the proof lives outside your files, on the live profile, directory listing or article page as a visitor sees it, plus the confirmation sitting in the inbox.

**Why yes:** Because work only on accounts the owner controls or is authorised to manage. Never impersonate another person or organisation, create fake accounts, or misrepresent identity, history or eligibility on a form. If the only available options are false, stop and report that, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** One routine edit to your own profile, with no submission or review state to track, does not need the full ledger. Across many platforms or editorial submissions, though, collapsing created, submitted and published into one cheerful count invites duplicate pitches and claims you cannot prove, and editors remember that longer than you do.

## Diagram

```mermaid
flowchart TD
    S0["Confirm scope and authority: owner-controlled accounts only, exact copy approved before public or sensitive submission"] --> S1["Preflight each platform: canonical source sheet, existing account, sign-in method, correct session and field limits"] --> S2["Work one verified state at a time, keeping created, submitted, pending, scheduled, published and verified separate with evidence"] --> S3["Report the full inventory by state, with public URL, reference number or confirmation time for every claim"]
```

Read it top to bottom. Each box in account truth must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are for multi-platform profile updates, directory and editorial submissions, article publishing and account setup, when created, submitted, pending, scheduled, published and verified must stay separate. A careful run:

1. Confirm scope and authority: owner-controlled accounts only, exact copy approved before public or sensitive submission..
2. Preflight each platform: canonical source sheet, existing account, sign-in method, correct session and field limits..
3. Work one verified state at a time, keeping created, submitted, pending, scheduled, published and verified separate with evidence..
4. Report the full inventory by state, with public URL, reference number or confirmation time for every claim..

The output is the account-truth result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Work only on accounts the owner controls or is authorised to manage. Never impersonate another person or organisation, create fake accounts, or misrepresent identity, history or eligibility on a form. If the only available options are false, stop and report that.
- Never ask the owner for an existing username or password. Use the platform's approved sign-in route. When account creation is authorised and registration is mandatory, use a unique generated password for that site through an approved secure route.
- Never bypass a human check, verification step or platform restriction, and never retry a step a platform has refused in order to get around the refusal. Name the blocker and the one action only the owner can take.
- Show exact copy, media, destination and timing for approval before a public claim, pitch, article or sensitive submission. Approval covers only the version the owner saw; a changed version needs fresh approval.
- Do not use this skill for social posts and captions governed by a publishing workflow, or for a single routine profile edit with no state to track.
- Build one canonical source sheet from the owner's brief and current records before opening any platform. Keep display name, handle, headline, bio, location, links and asset files as separate fields, and note which facts are verified and which are not. Never invent achievements, metrics, dates or history to fill a field.
- Check whether an account already exists and which sign-in method it uses before asking for anything. Treat provider sign-in, magic link and passwordless accounts as distinct from password accounts.
- Confirm the correct browser session and account before editing. Stop and surface the mismatch when the signed-in identity, browser profile or account owner is not the one the task names.
- Check field length limits, image crop and overlap, scheduling controls, timezone handling, human checks and approval requirements on the first platform pass. Record a limit as a platform constraint instead of retrying the same input.
- Pilot the full flow on one platform first when sign-in method, field limits or scheduling behaviour are unknown. Apply the verified pattern to the rest of the queue.
- Keep one browser task or session per platform thread and continue that same session for follow-up steps. Do not start a competing session for the same account.
- When a platform reports an owner change or a login step fails, stop retrying that step. Re-establish session and account identity first, then resume from the last verified state.
- Track account creation, submission, pending review, scheduling, publication and verified live state as separate states for every platform. Never merge them into one progress count. Use [references/state-ledger.md](references/state-ledger.md) for the ledger format.
- Treat a success screen as unconfirmed until a reference number, confirmation message, scheduled entry or public URL proves it. Read the result back from the platform or its confirmation channel.
- When a submission outcome is uncertain, check the account, inbox or public page before resubmitting. Record it as unconfirmed and name the date or signal that would justify one resubmit. Duplicate submissions damage credibility with editors and directories.
- For long-form publishing, confirm required length, platform-unique text, cover asset, audience and schedule timezone before drafting the queue. Verify each scheduled item in the platform's own list and keep refused schedule dates as drafts.
- For profile alignment, verify the public view after saving. Check display name against handle, headline truncation, link targets and banner and avatar overlap as a visitor sees them, not only in the edit form.
- Prepare copy and assets offline while a sign-in or human check is pending, so the blocked platform does not stall the whole queue.
- When the owner asks where things stand, report a complete inventory across platforms. Separate live, scheduled, pending, unconfirmed, blocked and not started items, with counts per state.
- Label self-published work as self-published, and earned coverage only when an independent outlet published it. Never present pending review as acceptance, or syndication as editorial coverage.
- Record the evidence for each claimed state beside the item: public URL, reference number or confirmation time. Drop any claim that has no such evidence.
- Lead with the bottom line and the next owned action. Keep interim updates out of a run the owner asked to execute quietly, while still stopping for approval, a blocker or a stop instruction.
- Split a large queue by state rather than by platform when recovering from failures. Clear unconfirmed items before starting new submissions.

## Finish checklist

- [ ] Confirm scope and authority: owner-controlled accounts only, exact copy approved before public or sensitive submission
- [ ] Preflight each platform: canonical source sheet, existing account, sign-in method, correct session and field limits
- [ ] Work one verified state at a time, keeping created, submitted, pending, scheduled, published and verified separate with evidence
- [ ] Report the full inventory by state, with public URL, reference number or confirmation time for every claim
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear

## Numbers, honestly

Real numbers for this skill, no invented statistics:

- Method steps: 4. Skipping one is a named decision, not a shortcut.
- Kit size: 99 skills, locked. This is one of them, with its own repo and evals.
- Cost of doing it: minutes of structure before the work starts.
- Cost of skipping it: rework after the work looks finished, which is where trust and money actually leak.
- Pass bar: every checklist item done, or the skipped item named with a reason.

Checklist items to pass: 7. Description length: 487 characters, written to trigger this skill and not its neighbours.

Plain rule for account truth: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Align profiles and track publishing or submission state across web platforms without overstating progress.

Start here: Confirm scope and authority: owner-controlled accounts only, exact copy approved before public or sensitive submission.

You need before starting: the actual account truth request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the account truth work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Confirm scope and authority: owner-controlled accounts only, exact copy approved before public or sensitive submission | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Report the full inventory by state, with public URL, reference number or confirmation time for every claim | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (confirm scope and authority: owner-controlled accounts only, exact copy approved before public or sensitive submission.) because the output already looks finished.
- Rushing past step 2 (preflight each platform: canonical source sheet, existing account, sign-in method, correct session and field limits.) because the output already looks finished.
- Rushing past step 3 (work one verified state at a time, keeping created, submitted, pending, scheduled, published and verified separate with evidence.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For account-truth, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (confirm scope and authority: owner-controlled accounts only, exact copy approved before public or sensitive submission), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches account truth and anyone else sees the result, no. For a private draft nobody will act on, do step one (confirm scope and authority: owner-controlled accounts only, exact copy approved before public or sensitive submission) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For account-truth, the risky gap is usually: work only on accounts the owner controls or is authorised to manage. Never impersonate another person or organisation, create fake accounts, or misrepresent identity, history or eligibility on a form. If the only available options are false, stop and report that.

**How do I know it worked?** The last step is done and evidenced: report the full inventory by state, with public URL, reference number or confirmation time for every claim. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use account-truth when the request sounds like: "created, submitted, pending, scheduled, published and verified must stay separate", "help me with account truth", or any task where skipping confirm scope and authority: owner-controlled accounts only, exact copy approved before public or sensitive submission would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For account-truth, the evidence must cover the final step: report the full inventory by state, with public URL, reference number or confirmation time for every claim.

## Before and after

Before: confirm scope and authority: owner-controlled accounts only, exact copy approved before public or sensitive submission skipped, output looks finished, mistakes surface late.
After account-truth: report the full inventory by state, with public URL, reference number or confirmation time for every claim is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair account-truth with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
