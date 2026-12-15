# Contributing and maintenance

This kit is actively maintained by Arun Dharavath.

## How changes land

1. Open an issue first for bugs, wrong routing, or a mistake a skill should prevent. Include the prompt you used, the agent and model, and what happened.
2. Fixes land as pull requests against this kit repo, which is the source of truth. Dedicated skill repos are mirrors; never edit them directly.
3. Every behaviour or description change needs an eval case in evals/ and a recorded run before merge.
4. Merged changes bump the changed skill version, update CHANGELOG.md, sync dedicated mirrors, and publish as a GitHub Release with the same version.
5. No invented claims: no fake users, installs, metrics or coverage in docs, releases or announcements.

## What gets accepted

- A real mistake beginners or operators make with AI, turned into a checkable reflex.
- Sharper trigger descriptions with eval evidence.
- Portability fixes for a specific agent, verified against that agent's own install route.

## What does not

- Vendor lock-in, required scripts or packages, detection evasion, bulk unsolicited outreach, or anything that misrepresents a person on a form or profile.
