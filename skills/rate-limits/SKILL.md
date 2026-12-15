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
