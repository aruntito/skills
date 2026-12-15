# skills

The complete kit: Agent Skills by [Arun Dharavath](https://github.com/aruntito), Founder & CEO of TITORA. Plain Markdown, no dependencies, MIT licensed.

Built from real mistakes: acting on assumptions, sending to the wrong thread, calling work done on a success screen, sounding like a template, trusting the first AI answer. Everyone makes these mistakes with AI. These skills exist so beginners skip them and work like advanced operators: brief clearly, think before acting, verify before claiming, write like a human, stay safe.

Merged is not deployed. Submitted is not published. A success screen is not proof.

## Foundation skills: beginner to advanced

Start here if you are new to working with AI. Each one prevents a class of mistake and teaches the reflex as it works.

| Skill | Mistake it prevents | Dedicated repo |
| --- | --- | --- |
| [brief-your-ai](skills/brief-your-ai/SKILL.md) | Vague requests that force the AI to guess audience, facts, scope and format. Builds outcome, context, constraints, examples, format and approval gates before work starts. | [aruntito/brief-your-ai](https://github.com/aruntito/brief-your-ai) |
| [think-before-you-act](skills/think-before-you-act/SKILL.md) | Right action, wrong person, wrong thread, wrong language, stale information. Verifies who, what, where, language and facts before drafting or doing. | [aruntito/think-before-you-act](https://github.com/aruntito/think-before-you-act) |
| [verify-before-you-claim](skills/verify-before-you-claim/SKILL.md) | Repeating invented facts and calling work done on a success message. Checks primary evidence, currency and separate states before any claim. | [aruntito/verify-before-you-claim](https://github.com/aruntito/verify-before-you-claim) |
| [write-like-a-human](skills/write-like-a-human/SKILL.md) | Corporate, templated, over-polished writing that makes the sender look smaller. Writes from the person's real material, matched to length, energy and language. | [aruntito/write-like-a-human](https://github.com/aruntito/write-like-a-human) |
| [stay-safe-with-ai](skills/stay-safe-with-ai/SKILL.md) | Leaked passwords and keys, fake paid orders, false form claims, hidden instructions in outside content. Protects secrets, money and identity. | [aruntito/stay-safe-with-ai](https://github.com/aruntito/stay-safe-with-ai) |

## Operator skills: advanced work

| Skill | What it does | Dedicated repo |
| --- | --- | --- |
| [verified-release-work](skills/verified-release-work/SKILL.md) | Verify a code release end to end before claiming it shipped: source of truth, shared-layer UI consistency, CI for the exact head commit, the proven deploy route, and the rendered live result. | [aruntito/verified-release-work](https://github.com/aruntito/verified-release-work) |
| [verified-web-account-work](skills/verified-web-account-work/SKILL.md) | Align profiles and track publishing or submission state across web platforms, keeping created, submitted, pending, scheduled, published and verified as separate states with evidence. | [aruntito/verified-web-account-work](https://github.com/aruntito/verified-web-account-work) |
| [batch-message-replies](skills/batch-message-replies/SKILL.md) | Draft and send batches of inbox replies in the owner's own voice: every thread read in full, drafts varied per person, exact-draft approval before any send, each reply verified in its own thread. | [aruntito/batch-message-replies](https://github.com/aruntito/batch-message-replies) |
| [handover-without-loss](skills/handover-without-loss/SKILL.md) | Hand work to another AI, agent or person without losing decisions, verified state, failed attempts or guardrails. | [aruntito/handover-without-loss](https://github.com/aruntito/handover-without-loss) |
| [debug-with-evidence](skills/debug-with-evidence/SKILL.md) | Reproduce first, one hypothesis and one change at a time, prove the fix instead of guessing. | [aruntito/debug-with-evidence](https://github.com/aruntito/debug-with-evidence) |
| [fix-the-system-not-the-page](skills/fix-the-system-not-the-page/SKILL.md) | Fix UI, theme and branding at the shared system layer, audited across every route, never page by page. | [aruntito/fix-the-system-not-the-page](https://github.com/aruntito/fix-the-system-not-the-page) |
| [distribute-before-you-launch](skills/distribute-before-you-launch/SKILL.md) | Canonical home, AEO/GEO answer surface, indexing, registries and launch channels planned before launch day. | [aruntito/distribute-before-you-launch](https://github.com/aruntito/distribute-before-you-launch) |
| [content-without-repeating](skills/content-without-repeating/SKILL.md) | Audit the queue, rotate fields and formats, one new angle per piece, platform-unique. | [aruntito/content-without-repeating](https://github.com/aruntito/content-without-repeating) |
| [backup-before-you-delete](skills/backup-before-you-delete/SKILL.md) | Exact scope, proven backup and restore, reversible first, before any destructive operation. | [aruntito/backup-before-you-delete](https://github.com/aruntito/backup-before-you-delete) |

Each skill also has its own dedicated repository for people who want just one. This repository is the source of truth; dedicated repos mirror the same `SKILL.md` and references, synced and checked for drift with `scripts/sync_dedicated.py`.

## Install: per AI, not one global process

The skill content is the same everywhere. Installation is not: each AI has its own skills folder, upload flow or invocation style. Follow the route for your AI in **[PORTABILITY.md](PORTABILITY.md)**: Muse, OpenAI Dots, Grok Bot and Grok Build, Claude Code, Claude apps, ChatGPT, Codex, Cursor, GitHub Copilot / VS Code, Gemini CLI, messaging-platform bots, other Agent Skills agents, and a paste-in fallback for any AI without skills support.

## How skills are built here

- One folder per skill under `skills/`, `SKILL.md` with YAML frontmatter, name matching the folder.
- Only specification frontmatter fields, no vendor-only fields, hooks or required scripts, so the same folder installs through each agent's own route.
- Instructions an agent can act on, with scope, anti-triggers and stop conditions for irreversible steps.
- A report format that separates verified evidence from agent-reported claims.
- Trigger and behaviour evals under `evals/` for every skill.
- Dedicated repos are mirrors, never edited independently. Edit here, run the sync check, then publish both.

## FAQ

**What is an Agent Skill (SKILL.md)?** A folder with a `SKILL.md` file that teaches an AI agent a repeatable workflow. Agents read the description first and load full instructions when a task matches.

**Do these work with Muse, Dots, Grok Bot, Claude Code, ChatGPT, Codex, Cursor, Copilot and Gemini CLI?** The content is the same for every AI. Installation is per AI, documented in [PORTABILITY.md](PORTABILITY.md), with a paste-in fallback for any AI without skills support.

**What mistakes do they prevent?** Vague briefs, wrong-person or stale-draft actions, claims made from success screens, templated AI writing, leaked secrets and fake paid orders, unverified releases, merged account states, and botty batch replies.

**Are they free and maintained?** Yes, MIT licensed and actively maintained: pull requests, [CHANGELOG.md](CHANGELOG.md), recorded evals and GitHub Releases.

Keywords: agent skills, SKILL.md, AI agent skills, Claude Code skills, Codex skills, Cursor skills, Grok Bot skills, ChatGPT skills, prompt engineering, AI safety, beginner AI guide.

## Maintenance

Actively maintained. Every fix lands as a pull request in this repo, updates [CHANGELOG.md](CHANGELOG.md), syncs the dedicated mirrors, and publishes as a GitHub Release. Eval runs are recorded under `evals/`. See [CONTRIBUTING.md](CONTRIBUTING.md) for how to report a wrong routing or a mistake a skill should prevent.

## License

MIT. See [LICENSE](LICENSE).
