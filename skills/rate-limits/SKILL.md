---
name: rate-limits
description: Stop abuse, spam and brute force with rate limits and friction. Use when endpoints, forms, login, OTP or APIs are being hammered, scraped or spammed. Covers: limit by account, IP and action; slow down before blocking; cAPTCHA or proof-of-work only where abuse is proven; watch for distributed patterns. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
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

## When to use this

Use rate-limits when when endpoints, forms, login, OTP or APIs are being hammered, scraped or spammed. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Stop abuse, spam and brute force with rate limits and friction.

**Why:** Unlimited is an invitation. Every public action needs a budget. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Founders, builders, creators, freelancers and teams using an AI agent for this work, and the AI itself, which needs explicit guardrails instead of vibes. Beginners get a safe default path; experienced operators get a checklist that catches the step they would have skipped under time pressure.

**How:** Follow the method in order: Limit by account, IP and action; login, OTP and password reset get the strictest budgets; Slow down before blocking; CAPTCHA or proof-of-work only where abuse is proven; friction costs real users too; Watch for distributed patterns; per-IP limits alone miss botnets; Alert on limit hits; abuse spikes are signal, not noise; Make limits configurable; attacks change faster than deploys; Limit by account, IP and action; login, OTP and password reset get the strictest budgets; Slow down before blocking; CAPTCHA or proof-of-work only where abuse is proven; friction costs real users too; Watch for distributed patterns; per-IP limits alone miss botnets; Alert on limit hits; abuse spikes are signal, not noise; Make limits configurable; attacks change faster than deploys. Each step produces evidence for the next; skipping a step is a decision that must be named, not an accident.

**When:** Use it when when endpoints, forms, login, OTP or APIs are being hammered, scraped or spammed. Earlier is cheaper: most corrections in this area cost ten times more after launch, sending, merging or publishing.

**Where:** In the repo, document, thread or product surface where the work actually lives, so the next person or agent finds the evidence in context, not in a chat that scrolls away.

**Why yes:** Because the cost is minutes of structure and the payoff is fewer reworks, fewer broken promises, and results another person can verify without trusting your memory.

**Why not:** Do not apply it mechanically to trivial, reversible, low-stakes tasks where the overhead exceeds the risk, and do not let the checklist replace judgement: if reality contradicts the method, name the contradiction, adapt, and record why.

## Diagram

```mermaid
flowchart TD
    S0["Limit by account IP and action"] --> S1["Slow down before blocking"] --> S2["CAPTCHA or proofofwork only where abuse is"] --> S3["Watch for distributed patterns"] --> S4["Alert on limit hits"] --> S5["Make limits configurable"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Limit by account, IP and action; login, OTP and password reset get the strictest budgets.
2. Slow down before blocking: progressive delays beat hard bans for real users.
3. CAPTCHA or proof-of-work only where abuse is proven; friction costs real users too.
4. Watch for distributed patterns; per-IP limits alone miss botnets.
5. Alert on limit hits; abuse spikes are signal, not noise.
6. Make limits configurable; attacks change faster than deploys.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- Rate limits protect money and reputation, not just servers.
- Never let retry logic amplify an attack into a self-DoS.
- Teach the reflex: budget every public action, alert on hits.

## Finish checklist

- [ ] Limit by account IP and action
- [ ] Slow down before blocking
- [ ] CAPTCHA or proofofwork only where abuse is
- [ ] Watch for distributed patterns
- [ ] Alert on limit hits
- [ ] Make limits configurable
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

In one line: Stop abuse, spam and brute force with rate limits and friction.

Start here: Limit by account, IP and action; login, OTP and password reset get the strictest budgets.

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

- Rate limits protect money and reputation, not just servers.
- Never let retry logic amplify an attack into a self-DoS.
- Teach the reflex: budget every public action, alert on hits.

## If it goes wrong

Stop. Say what happened, what it affected, and what is still true. Fix the smallest cause first, verify again, and write the lesson into the checklist so the same failure cannot repeat quietly. Hiding a mistake costs more than the mistake.

## Questions people ask

**Is this overkill for small work?** For tiny reversible work, use the short version: first step, last check, done. For anything public, paid, sent in your name or hard to undo, use the full method.

**What if a step cannot be done?** Name it, say why, and get a decision. A named gap is manageable. A hidden gap is a future incident.

**How do I know it worked?** The finish checklist is complete and the live result matches the original request. Effort is not evidence.

## Related skills

Start with brief-first when the request is vague, think-first before acting, and verify-first before claiming anything is done. Then use the specialist skill for the task itself.
