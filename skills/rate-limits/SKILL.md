---
name: rate-limits
description: "Stop abuse, spam and brute force with rate limits and friction. Use when endpoints, forms, login, OTP or APIs are being hammered, scraped or spammed. Covers limit by account, IP and action; slow down before blocking; cAPTCHA or proof-of-work only where abuse is proven; watch for distributed patterns. For anyone doing rate limits with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.7.0"
---

# Rate Limit Abuse

Unlimited is an invitation. Every public action needs a budget.

## The method

1. Limit by account, IP and action; login, OTP and password reset get the strictest budgets.
2. Slow down before blocking: progressive delays beat hard bans for real users.
3. CAPTCHA or proof-of-work only where abuse is proven; friction costs real users too.
4. Watch for distributed patterns; per-IP limits alone miss botnets.
5. Alert on limit hits; abuse spikes are signal, not noise.
6. Make limits configurable; attacks change faster than deploys.

## Rules

- Rate limits protect money and reputation, not just servers.
- Never let retry logic amplify an attack into a self-DoS.
- Teach the reflex: budget every public action, alert on hits.

## Security reflex

Budget every public action by account, IP and action. Slow down before blocking, add friction only where abuse is proven, alert on hits.

## When to use this

Use rate-limits when endpoints, forms, login, OTP or APIs are being hammered, scraped or spammed. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Stop abuse, spam and brute force with rate limits and friction.

**Why:** Unlimited is an invitation. Every public action needs a budget. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when endpoints, forms, login, OTP or APIs are being hammered, scraped or spammed, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 6 method steps below in order, starting with: Limit by account, IP and action; login, OTP and password reset get the strictest budgets. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when endpoints, forms, login, OTP or APIs are being hammered, scraped or spammed. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** At login, OTP, password reset, public forms, and the API gateway, where delays, blocks, and limit hits are logged and alerted on. The proof lives in abuse dashboards and in limit settings that can be tightened without a deploy.

**Why yes:** Because rate limits protect money and reputation, not just servers, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** An internal tool behind single sign-on with a few known users may need only a coarse cap. On public auth or messaging endpoints, shortening the work invites credential stuffing, SMS bill abuse, and spam that a per-IP rule alone will not stop.

## Diagram

```mermaid
flowchart TD
    S0["Limit by account IP and action"] --> S1["Slow down before blocking"] --> S2["CAPTCHA or proofofwork only where abuse is"] --> S3["Watch for distributed patterns"] --> S4["Alert on limit hits"] --> S5["Make limits configurable"]
```

Read it top to bottom. Each box in rate limits must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are endpoints, forms, login, OTP or APIs are being hammered, scraped or spammed. A careful run:

1. Limit by account, IP and action; login, OTP and password reset get the strictest budgets..
2. Slow down before blocking: progressive delays beat hard bans for real users..
3. CAPTCHA or proof-of-work only where abuse is proven; friction costs real users too..
4. Watch for distributed patterns; per-IP limits alone miss botnets..
5. Alert on limit hits; abuse spikes are signal, not noise..
6. Make limits configurable; attacks change faster than deploys..

The output is the rate-limits result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Ignoring this rule: rate limits protect money and reputation, not just servers.
- Ignoring this rule: never let retry logic amplify an attack into a self-DoS.
- Ignoring this rule: teach the reflex: budget every public action, alert on hits.

## Finish checklist

- [ ] Limit by account, IP and action; login, OTP and password reset get the strictest budgets
- [ ] Slow down before blocking: progressive delays beat hard bans for real users
- [ ] CAPTCHA or proof-of-work only where abuse is proven; friction costs real users too
- [ ] Watch for distributed patterns; per-IP limits alone miss botnets
- [ ] Alert on limit hits; abuse spikes are signal, not noise
- [ ] Make limits configurable; attacks change faster than deploys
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

Checklist items to pass: 9. Description length: 378 characters, written to trigger this skill and not its neighbours.

Plain rule for rate limits: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Stop abuse, spam and brute force with rate limits and friction.

Start here: Limit by account, IP and action; login, OTP and password reset get the strictest budgets.

You need before starting: the actual rate limits request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the rate limits work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Limit by account, IP and action; login, OTP and password reset get the strictest budgets | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Make limits configurable; attacks change faster than deploys | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (limit by account, IP and action; login, OTP and password reset get the strictest budgets.) because the output already looks finished.
- Rushing past step 2 (slow down before blocking: progressive delays beat hard bans for real users.) because the output already looks finished.
- Rushing past step 3 (cAPTCHA or proof-of-work only where abuse is proven; friction costs real users too.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For rate-limits, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (limit by account, IP and action; login, OTP and password reset get the strictest budgets), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches rate limits and anyone else sees the result, no. For a private draft nobody will act on, do step one (limit by account, IP and action; login, OTP and password reset get the strictest budgets) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For rate-limits, the risky gap is usually: rate limits protect money and reputation, not just servers.

**How do I know it worked?** The last step is done and evidenced: make limits configurable; attacks change faster than deploys. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use rate-limits when the request sounds like: "this work comes up", "help me with rate limits", or any task where skipping limit by account, IP and action; login, OTP and password reset get the strictest budgets would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For rate-limits, the evidence must cover the final step: make limits configurable; attacks change faster than deploys.

## Before and after

Before: limit by account, IP and action; login, OTP and password reset get the strictest budgets skipped, output looks finished, mistakes surface late.
After rate-limits: make limits configurable; attacks change faster than deploys is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair rate-limits with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
