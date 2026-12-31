---
name: privacy-first
description: "Build privacy into products instead of bolting on a policy. Use when collecting user data, adding analytics or tracking, sharing data with vendors, or writing privacy terms. Covers collect the minimum for a named purpose; consent is specific and revocable; know every vendor that touches data and what they do with it; users can export and delete their data without begging support. For anyone doing privacy first with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.7.0"
---

# Privacy By Design

The safest data is the data you never collected. Every field is liability with a storage bill.

## The method

1. Collect the minimum for a named purpose; delete by default on a schedule.
2. Consent is specific and revocable; dark patterns are a trust and legal risk.
3. Know every vendor that touches data and what they do with it.
4. Users can export and delete their data without begging support.
5. Separate identity from behaviour data where analytics allows.
6. Write the privacy policy from the actual data map, not a template.

## Rules

- If you cannot explain why you collect it, stop collecting it.
- Privacy promises must match the database, not the marketing page.
- Teach the reflex: minimum data, named purpose, delete by default.

## Security reflex

Collect the minimum for a named purpose. Consent specific and revocable, every vendor known, export and delete without begging support.

## When to use this

Use privacy-first when collecting user data, adding analytics or tracking, sharing data with vendors, or writing privacy terms. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Build privacy into products instead of bolting on a policy.

**Why:** The safest data is the data you never collected. Every field is liability with a storage bill. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when collecting user data, adding analytics or tracking, sharing data with vendors, or writing privacy terms, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: Collect the minimum for a named purpose; delete by default on a schedule. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when collecting user data, adding analytics or tracking, sharing data with vendors, or writing privacy terms. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** In the data map behind the privacy policy, in vendor settings where analytics and support tools receive fields, and in the export and delete flows a user can finish without begging support. Consent records and deletion schedules are where the promise is audited.

**Why yes:** Because if you cannot explain why you collect it, stop collecting it, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** A local prototype holding only your own test data can defer consent flows and vendor review. Collecting real user data first and writing the policy later is dangerous, because fields you never needed become breach exposure and deletion work you cannot undo.

## Diagram

```mermaid
flowchart TD
    S0["Collect the minimum for a named purpose"] --> S1["Consent is specific and revocable"] --> S2["Know every vendor that touches data and wh"] --> S3["Users can export and delete their data wit"] --> S4["Separate identity from behaviour data wher"] --> S5["Write the privacy policy from the actual d"]
```

Read it top to bottom. Each box in privacy first must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are collecting user data, adding analytics or tracking, sharing data with vendors, or writing privacy terms. A careful run:

1. Collect the minimum for a named purpose; delete by default on a schedule..
2. Consent is specific and revocable; dark patterns are a trust and legal risk..
3. Know every vendor that touches data and what they do with it..
4. Users can export and delete their data without begging support..
5. Separate identity from behaviour data where analytics allows..
6. Write the privacy policy from the actual data map, not a template..

The output is the privacy-first result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: if you cannot explain why you collect it, stop collecting it.
- Ignoring this rule: privacy promises must match the database, not the marketing page.
- Ignoring this rule: teach the reflex: minimum data, named purpose, delete by default.

## Finish checklist

- [ ] Collect the minimum for a named purpose; delete by default on a schedule
- [ ] Consent is specific and revocable; dark patterns are a trust and legal risk
- [ ] Know every vendor that touches data and what they do with it
- [ ] Users can export and delete their data without begging support
- [ ] Separate identity from behaviour data where analytics allows
- [ ] Write the privacy policy from the actual data map, not a template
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

Checklist items to pass: 9. Description length: 461 characters, written to trigger this skill and not its neighbours.

Plain rule for privacy first: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Build privacy into products instead of bolting on a policy.

Start here: Collect the minimum for a named purpose; delete by default on a schedule.

You need before starting: the actual privacy first request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the privacy first work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Collect the minimum for a named purpose; delete by default on a schedule | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Write the privacy policy from the actual data map, not a template | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (collect the minimum for a named purpose; delete by default on a schedule.) because the output already looks finished.
- Rushing past step 2 (consent is specific and revocable; dark patterns are a trust and legal risk.) because the output already looks finished.
- Rushing past step 3 (know every vendor that touches data and what they do with it.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For privacy-first, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (collect the minimum for a named purpose; delete by default on a schedule), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches privacy first and anyone else sees the result, no. For a private draft nobody will act on, do step one (collect the minimum for a named purpose; delete by default on a schedule) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For privacy-first, the risky gap is usually: if you cannot explain why you collect it, stop collecting it.

**How do I know it worked?** The last step is done and evidenced: write the privacy policy from the actual data map, not a template. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use privacy-first when the request sounds like: "this work comes up", "help me with privacy first", or any task where skipping collect the minimum for a named purpose; delete by default on a schedule would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For privacy-first, the evidence must cover the final step: write the privacy policy from the actual data map, not a template.

## Before and after

Before: collect the minimum for a named purpose; delete by default on a schedule skipped, output looks finished, mistakes surface late.
After privacy-first: write the privacy policy from the actual data map, not a template is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair privacy-first with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
