# skills

[![Validate skills](https://github.com/aruntito/skills/actions/workflows/validate.yml/badge.svg)](https://github.com/aruntito/skills/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![99 skills, locked](https://img.shields.io/badge/skills-99%20locked-black.svg)](https://aruntito.com/skills/)

99 Agent Skills. Locked. One stop, so you need no other skills.

Install all 99:

```bash
npx skills add aruntito/skills --all
```

Or pick a category at [aruntito.com/skills](https://aruntito.com/skills/#install). Each AI installs through its own route, see [PORTABILITY.md](PORTABILITY.md).

Recorded evals: trigger routing and behaviour scenarios for every skill, run in fresh Muse agents and graded against pass criteria in [evals/RESULTS-2026-12-16.md](evals/RESULTS-2026-12-16.md). Other agents still need their own install and run; behaviour varies by model.

If this kit saves you one wrong-thread send or one fake "done", star the repo so other beginners find it.

Every skill explains itself fully: what, why, who, how, when, where, why yes, why not, a diagram, a worked example, anti-patterns, a finish checklist, real numbers, quick start, do and do not, common mistakes, recovery and FAQ. Plain English. No invented statistics.

Categories: foundation, operator, craft, business and data, security, planning, design, marketing, career, communication, commerce, community, mobile, ops, product and life.


The complete kit: Agent Skills by [Arun Dharavath](https://github.com/aruntito), Founder & CEO of TITORA. Plain Markdown, no dependencies, MIT licensed.

Built from real mistakes: acting on assumptions, sending to the wrong thread, calling work done on a success screen, sounding like a template, trusting the first AI answer. Everyone makes these mistakes with AI. These skills exist so beginners skip them and work like advanced operators: brief clearly, think before acting, verify before claiming, write like a human, stay safe.

Merged is not deployed. Submitted is not published. A success screen is not proof.

## Foundation skills: beginner to advanced

Start here if you are new to working with AI. Each one prevents a class of mistake and teaches the reflex as it works.

| Skill | Mistake it prevents | Dedicated repo |
| --- | --- | --- |
| [brief-first](skills/brief-first/SKILL.md) | Vague requests that force the AI to guess audience, facts, scope and format. Builds outcome, context, constraints, examples, format and approval gates before work starts. | [aruntito/brief-first](https://github.com/aruntito/brief-first) |
| [think-first](skills/think-first/SKILL.md) | Right action, wrong person, wrong thread, wrong language, stale information. Verifies who, what, where, language and facts before drafting or doing. | [aruntito/think-first](https://github.com/aruntito/think-first) |
| [verify-first](skills/verify-first/SKILL.md) | Repeating invented facts and calling work done on a success message. Checks primary evidence, currency and separate states before any claim. | [aruntito/verify-first](https://github.com/aruntito/verify-first) |
| [human-voice](skills/human-voice/SKILL.md) | Corporate, templated, over-polished writing that makes the sender look smaller. Writes from the person's real material, matched to length, energy and language. | [aruntito/human-voice](https://github.com/aruntito/human-voice) |
| [stay-safe](skills/stay-safe/SKILL.md) | Leaked passwords and keys, fake paid orders, false form claims, hidden instructions in outside content. Protects secrets, money and identity. | [aruntito/stay-safe](https://github.com/aruntito/stay-safe) |

## Operator skills: advanced work

| Skill | What it does | Dedicated repo |
| --- | --- | --- |
| [ship-verified](skills/ship-verified/SKILL.md) | Verify a code release end to end before claiming it shipped: source of truth, shared-layer UI consistency, CI for the exact head commit, the proven deploy route, and the rendered live result. | [aruntito/ship-verified](https://github.com/aruntito/ship-verified) |
| [account-truth](skills/account-truth/SKILL.md) | Align profiles and track publishing or submission state across web platforms, keeping created, submitted, pending, scheduled, published and verified as separate states with evidence. | [aruntito/account-truth](https://github.com/aruntito/account-truth) |
| [reply-batch](skills/reply-batch/SKILL.md) | Draft and send batches of inbox replies in the owner's own voice: every thread read in full, drafts varied per person, exact-draft approval before any send, each reply verified in its own thread. | [aruntito/reply-batch](https://github.com/aruntito/reply-batch) |
| [handover-clean](skills/handover-clean/SKILL.md) | Hand work to another AI, agent or person without losing decisions, verified state, failed attempts or guardrails. | [aruntito/handover-clean](https://github.com/aruntito/handover-clean) |
| [debug-evidence](skills/debug-evidence/SKILL.md) | Reproduce first, one hypothesis and one change at a time, prove the fix instead of guessing. | [aruntito/debug-evidence](https://github.com/aruntito/debug-evidence) |
| [fix-system](skills/fix-system/SKILL.md) | Fix UI, theme and branding at the shared system layer, audited across every route, never page by page. | [aruntito/fix-system](https://github.com/aruntito/fix-system) |
| [distribute-first](skills/distribute-first/SKILL.md) | Canonical home, AEO/GEO answer surface, indexing, registries and launch channels planned before launch day. | [aruntito/distribute-first](https://github.com/aruntito/distribute-first) |
| [content-fresh](skills/content-fresh/SKILL.md) | Audit the queue, rotate fields and formats, one new angle per piece, platform-unique. | [aruntito/content-fresh](https://github.com/aruntito/content-fresh) |
| [backup-first](skills/backup-first/SKILL.md) | Exact scope, proven backup and restore, reversible first, before any destructive operation. | [aruntito/backup-first](https://github.com/aruntito/backup-first) |

## Craft skills: frontend, backend, code, writing, publishing

| Skill | What it does | Dedicated repo |
| --- | --- | --- |
| [ui-states](skills/ui-states/SKILL.md) | Design every interface state, not just the happy path. Use when building frontend screens, forms, lists, dashboards or any UI that loads data, can be empty, or can fail. | [aruntito/ui-states](https://github.com/aruntito/ui-states) |
| [api-contracts](skills/api-contracts/SKILL.md) | Design and change APIs without breaking consumers. Use when creating endpoints, changing request or response shapes, versioning, or integrating a third-party API. | [aruntito/api-contracts](https://github.com/aruntito/api-contracts) |
| [auth-basics](skills/auth-basics/SKILL.md) | Get authentication and authorisation right without inventing your own. Use when adding login, sessions, tokens, roles, permissions or password flows to an app. | [aruntito/auth-basics](https://github.com/aruntito/auth-basics) |
| [readable-code](skills/readable-code/SKILL.md) | Write code the next person can change safely. Use when writing or reviewing code, naming things, structuring functions, or when AI-generated code works but nobody can maintain it. | [aruntito/readable-code](https://github.com/aruntito/readable-code) |
| [edit-hard](skills/edit-hard/SKILL.md) | Edit writing down to what earns its place. Use when a draft is long, soft, repetitive or corporate, before publishing posts, pages, emails or documents. | [aruntito/edit-hard](https://github.com/aruntito/edit-hard) |
| [publish-check](skills/publish-check/SKILL.md) | Publish posts, articles, videos and pages without the usual misses. Use before hitting publish on any platform, scheduling content, or releasing a page. | [aruntito/publish-check](https://github.com/aruntito/publish-check) |
| [test-matters](skills/test-matters/SKILL.md) | Write tests that catch real failures instead of chasing coverage. Use when adding tests, fixing bugs, refactoring, or deciding what an AI-generated test suite actually proves. | [aruntito/test-matters](https://github.com/aruntito/test-matters) |
| [fast-default](skills/fast-default/SKILL.md) | Make websites and apps fast by default instead of optimising later. Use when building pages, adding images or scripts, or when load time and Core Web Vitals are hurting users and ranking. | [aruntito/fast-default](https://github.com/aruntito/fast-default) |
| [a11y-default](skills/a11y-default/SKILL.md) | Build accessible interfaces from the start. Use when creating UI, forms, content or documents, checking contrast, keyboard use, labels and screen-reader behaviour. | [aruntito/a11y-default](https://github.com/aruntito/a11y-default) |
| [ship-small](skills/ship-small/SKILL.md) | Scope work into the smallest shippable slice that proves value. Use when a project, feature or launch keeps growing, deadlines slip, or everything must be perfect before anyone sees it. | [aruntito/ship-small](https://github.com/aruntito/ship-small) |
| [clean-commits](skills/clean-commits/SKILL.md) | Make git history readable and safe to review. Use when committing, branching, opening pull requests, or untangling messy history before merge. | [aruntito/clean-commits](https://github.com/aruntito/clean-commits) |
| [docs-clear](skills/docs-clear/SKILL.md) | Write documentation people actually use. Use for READMEs, guides, help pages, API docs and internal runbooks that nobody reads or trusts. | [aruntito/docs-clear](https://github.com/aruntito/docs-clear) |

## Business, data and AI skills

| Skill | What it does | Dedicated repo |
| --- | --- | --- |
| [price-value](skills/price-value/SKILL.md) | Price products and services on value and costs, not fear. Use when setting or raising prices, packaging plans, discounting, or copying competitor pricing without knowing your numbers. | [aruntito/price-value](https://github.com/aruntito/price-value) |
| [sell-clean](skills/sell-clean/SKILL.md) | Sell and do outreach without spam, fake urgency or burned trust. Use when writing outreach, follow-ups, launch posts or sales pages, or when growth tactics feel dirty. | [aruntito/sell-clean](https://github.com/aruntito/sell-clean) |
| [support-calm](skills/support-calm/SKILL.md) | Handle customer support that calms people and fixes root causes. Use when replying to angry customers, refunds, outages, complaints or repeated tickets. | [aruntito/support-calm](https://github.com/aruntito/support-calm) |
| [metrics-matter](skills/metrics-matter/SKILL.md) | Choose and read business and product metrics without vanity numbers. Use when building dashboards, reporting growth, setting goals or deciding from data. | [aruntito/metrics-matter](https://github.com/aruntito/metrics-matter) |
| [honest-charts](skills/honest-charts/SKILL.md) | Make charts and dashboards that tell the truth clearly. Use when visualising data, building reports, or when a chart looks impressive but misleads. | [aruntito/honest-charts](https://github.com/aruntito/honest-charts) |
| [eval-ai](skills/eval-ai/SKILL.md) | Evaluate AI output and agents with tests instead of vibes. Use when adopting a model, skill, prompt or agent, comparing tools, or before trusting AI on important work. | [aruntito/eval-ai](https://github.com/aruntito/eval-ai) |
| [agent-guards](skills/agent-guards/SKILL.md) | Set guardrails for AI agents that act in the real world. Use when giving an agent tools, accounts, money, messaging or production access, or designing approval flows. | [aruntito/agent-guards](https://github.com/aruntito/agent-guards) |
| [learn-building](skills/learn-building/SKILL.md) | Learn skills by building real things instead of consuming courses. Use when starting a new field, planning study, or stuck in tutorial loops without output. | [aruntito/learn-building](https://github.com/aruntito/learn-building) |
| [focus-one](skills/focus-one/SKILL.md) | Choose and protect one priority when everything feels urgent. Use when overloaded, context-switching, running many projects, or when progress is spread thin everywhere. | [aruntito/focus-one](https://github.com/aruntito/focus-one) |
| [cashflow-first](skills/cashflow-first/SKILL.md) | Run business money by cashflow, not just profit on paper. Use when planning spending, hiring, inventory, ads, or when revenue grows but the bank balance does not. | [aruntito/cashflow-first](https://github.com/aruntito/cashflow-first) |

## Security skills

| Skill | What it does | Dedicated repo |
| --- | --- | --- |
| [threat-model](skills/threat-model/SKILL.md) | Threat model a feature or system before building it. Use when designing anything with users, money, data or public exposure, or reviewing where an attacker would actually go. | [aruntito/threat-model](https://github.com/aruntito/threat-model) |
| [secrets-safe](skills/secrets-safe/SKILL.md) | Handle passwords, keys and tokens without leaking them. Use when setting up env vars, CI secrets, API keys, sharing credentials with a team or AI, or after a possible leak. | [aruntito/secrets-safe](https://github.com/aruntito/secrets-safe) |
| [validate-input](skills/validate-input/SKILL.md) | Validate and sanitise every input at the boundary. Use when building forms, APIs, uploads, webhooks or anything accepting user or third-party data. | [aruntito/validate-input](https://github.com/aruntito/validate-input) |
| [deps-audit](skills/deps-audit/SKILL.md) | Audit dependencies and supply chain risk before they audit you. Use when adding packages, updating libraries, reviewing lockfiles, or after a vulnerability disclosure. | [aruntito/deps-audit](https://github.com/aruntito/deps-audit) |
| [incident-ready](skills/incident-ready/SKILL.md) | Respond to security incidents and outages calmly and in order. Use when something is breached, down, leaking or behaving like an attack, or preparing a runbook before it happens. | [aruntito/incident-ready](https://github.com/aruntito/incident-ready) |
| [privacy-first](skills/privacy-first/SKILL.md) | Build privacy into products instead of bolting on a policy. Use when collecting user data, adding analytics or tracking, sharing data with vendors, or writing privacy terms. | [aruntito/privacy-first](https://github.com/aruntito/privacy-first) |
| [secure-review](skills/secure-review/SKILL.md) | Review code for security flaws, not just correctness. Use when reviewing pull requests, AI-generated code, auth or payment changes, or before release. | [aruntito/secure-review](https://github.com/aruntito/secure-review) |
| [rate-limits](skills/rate-limits/SKILL.md) | Stop abuse, spam and brute force with rate limits and friction. Use when endpoints, forms, login, OTP or APIs are being hammered, scraped or spammed. | [aruntito/rate-limits](https://github.com/aruntito/rate-limits) |

## Planning skills

| Skill | What it does | Dedicated repo |
| --- | --- | --- |
| [plan-backwards](skills/plan-backwards/SKILL.md) | Plan backwards from the outcome and deadline. Use when starting projects, launches, events or goals where the path is unclear and forward planning keeps drifting. | [aruntito/plan-backwards](https://github.com/aruntito/plan-backwards) |
| [honest-roadmap](skills/honest-roadmap/SKILL.md) | Build roadmaps that survive contact with reality. Use when planning product quarters, sharing roadmaps publicly, or when dates keep slipping and trust is dropping. | [aruntito/honest-roadmap](https://github.com/aruntito/honest-roadmap) |
| [honest-estimates](skills/honest-estimates/SKILL.md) | Estimate work with ranges and evidence instead of single fake numbers. Use when quoting timelines, budgets or effort, planning sprints, or when AI gives suspiciously precise estimates. | [aruntito/honest-estimates](https://github.com/aruntito/honest-estimates) |
| [risk-list](skills/risk-list/SKILL.md) | Track project risks before they become incidents. Use when planning launches, migrations, partnerships or anything where one failure can sink the outcome. | [aruntito/risk-list](https://github.com/aruntito/risk-list) |
| [decision-log](skills/decision-log/SKILL.md) | Record decisions so teams and AIs stop relitigating them. Use when choices keep reopening, handovers lose context, or architecture and product calls need a trail. | [aruntito/decision-log](https://github.com/aruntito/decision-log) |
| [goals-work](skills/goals-work/SKILL.md) | Set goals and OKRs that change behaviour instead of decorating slides. Use when setting quarterly goals, personal targets, or when goals are hit on paper and nothing improves. | [aruntito/goals-work](https://github.com/aruntito/goals-work) |
| [status-updates](skills/status-updates/SKILL.md) | Write updates stakeholders actually read and trust. Use for weekly reports, investor updates, client status, launch comms or bad-news delivery. | [aruntito/status-updates](https://github.com/aruntito/status-updates) |
| [scope-guard](skills/scope-guard/SKILL.md) | Guard scope against silent growth that kills deadlines. Use when requests keep arriving mid-project, clients add just-one-more, or AI keeps expanding the task. | [aruntito/scope-guard](https://github.com/aruntito/scope-guard) |

## Design, marketing, career and more

| Skill | What it does | Dedicated repo |
| --- | --- | --- |
| [design-system](skills/design-system/SKILL.md) | Build a design system with tokens and shared components. Use when UI looks inconsistent across pages, starting a product UI, or fixing theme and branding drift. | [aruntito/design-system](https://github.com/aruntito/design-system) |
| [brand-identity](skills/brand-identity/SKILL.md) | Build a brand identity people recognise and trust. Use when naming, logo direction, voice, visual identity, or when a product looks generic and forgettable. | [aruntito/brand-identity](https://github.com/aruntito/brand-identity) |
| [db-design](skills/db-design/SKILL.md) | Design database schemas that stay correct as data grows. Use when modelling tables, relations, indexes, migrations or fixing slow and inconsistent data. | [aruntito/db-design](https://github.com/aruntito/db-design) |
| [observability](skills/observability/SKILL.md) | Add logging, metrics and alerts so production tells you the truth. Use when launching, debugging blind, setting alerts, or after an incident nobody saw coming. | [aruntito/observability](https://github.com/aruntito/observability) |
| [seo-basics](skills/seo-basics/SKILL.md) | Do SEO that earns search traffic honestly. Use when launching pages, fixing indexing, writing for search, or when traffic depends on Google and AI answers. | [aruntito/seo-basics](https://github.com/aruntito/seo-basics) |
| [landing-pages](skills/landing-pages/SKILL.md) | Build landing pages that convert without lying. Use when launching a product, campaign page, waitlist or pricing page that gets traffic but no signups. | [aruntito/landing-pages](https://github.com/aruntito/landing-pages) |
| [email-honest](skills/email-honest/SKILL.md) | Do email marketing people open without spam tactics. Use when building lists, newsletters, launch emails, sequences or fixing deliverability and unsubscribes. | [aruntito/email-honest](https://github.com/aruntito/email-honest) |
| [user-interviews](skills/user-interviews/SKILL.md) | Interview users to learn truth instead of collecting compliments. Use when validating ideas, researching problems, or when feedback is polite and useless. | [aruntito/user-interviews](https://github.com/aruntito/user-interviews) |
| [portfolio-proof](skills/portfolio-proof/SKILL.md) | Build a portfolio that proves skill with evidence. Use when job hunting, freelancing, applying, or when work exists but nobody can see or verify it. | [aruntito/portfolio-proof](https://github.com/aruntito/portfolio-proof) |
| [interview-prep](skills/interview-prep/SKILL.md) | Prepare for interviews with evidence and practice. Use when interviewing for jobs, freelancing calls, podcasts or any high-stakes conversation about your work. | [aruntito/interview-prep](https://github.com/aruntito/interview-prep) |
| [meetings-end](skills/meetings-end/SKILL.md) | Run meetings that end with decisions and owners. Use when meetings multiply, decisions stall, or updates could have been messages. | [aruntito/meetings-end](https://github.com/aruntito/meetings-end) |
| [feedback-lands](skills/feedback-lands/SKILL.md) | Give and receive feedback that improves work without damaging people. Use when reviewing work, managing, mentoring, or when feedback keeps causing defensiveness. | [aruntito/feedback-lands](https://github.com/aruntito/feedback-lands) |
| [negotiate-fair](skills/negotiate-fair/SKILL.md) | Negotiate deals, salary and contracts fairly and firmly. Use when pricing work, offers, partnerships, refunds or any agreement where both sides must live with the result. | [aruntito/negotiate-fair](https://github.com/aruntito/negotiate-fair) |
| [plain-contracts](skills/plain-contracts/SKILL.md) | Understand and write plain-language agreements. Use when signing client, vendor, partnership or employment terms, or drafting simple contracts without a lawyer for routine work. | [aruntito/plain-contracts](https://github.com/aruntito/plain-contracts) |
| [store-converts](skills/store-converts/SKILL.md) | Run an online store that converts and keeps trust. Use when launching e-commerce, fixing checkout drop-off, product pages, shipping or returns. | [aruntito/store-converts](https://github.com/aruntito/store-converts) |
| [community](skills/community/SKILL.md) | Build a community people stay in. Use when launching Discord, forum, group or audience community, or when members join and never speak. | [aruntito/community](https://github.com/aruntito/community) |
| [prompt-patterns](skills/prompt-patterns/SKILL.md) | Use proven prompt patterns for reliable AI output. Use when prompts give inconsistent results, building AI features, or teaching a team to prompt well. | [aruntito/prompt-patterns](https://github.com/aruntito/prompt-patterns) |
| [rag-basics](skills/rag-basics/SKILL.md) | Build retrieval-augmented generation that answers from your data honestly. Use when adding chat over documents, support bots, search answers or evaluating RAG quality. | [aruntito/rag-basics](https://github.com/aruntito/rag-basics) |

## Mobile, ops, product and life

| Skill | What it does | Dedicated repo |
| --- | --- | --- |
| [mobile-basics](skills/mobile-basics/SKILL.md) | Build mobile apps that feel native and survive real devices. Use when starting iOS/Android or cross-platform apps, or fixing jank, crashes and store rejection risks. | [aruntito/mobile-basics](https://github.com/aruntito/mobile-basics) |
| [store-ready](skills/store-ready/SKILL.md) | Prepare app store listings and submissions that pass review. Use when submitting to App Store or Play Store, fixing rejections, or writing store pages that convert. | [aruntito/store-ready](https://github.com/aruntito/store-ready) |
| [devops-basics](skills/devops-basics/SKILL.md) | Run infrastructure simply and reliably. Use when setting up servers, environments, deploys, domains, SSL or when ops is manual and fragile. | [aruntito/devops-basics](https://github.com/aruntito/devops-basics) |
| [ci-helps](skills/ci-helps/SKILL.md) | Set up CI that catches real problems fast. Use when builds are slow, flaky or ignored, or adding tests, lint and checks to a repo. | [aruntito/ci-helps](https://github.com/aruntito/ci-helps) |
| [safe-migrations](skills/safe-migrations/SKILL.md) | Run database and data migrations without downtime or loss. Use when changing schemas, moving data, backfilling or migrating platforms. | [aruntito/safe-migrations](https://github.com/aruntito/safe-migrations) |
| [queues-jobs](skills/queues-jobs/SKILL.md) | Design background jobs and queues that do not lose work. Use when adding async processing, emails, webhooks, retries or scheduled tasks. | [aruntito/queues-jobs](https://github.com/aruntito/queues-jobs) |
| [realtime](skills/realtime/SKILL.md) | Build realtime features like chat, presence and live updates reliably. Use when adding websockets, live feeds, collaboration or notifications. | [aruntito/realtime](https://github.com/aruntito/realtime) |
| [search-works](skills/search-works/SKILL.md) | Build search users trust. Use when adding product search, site search, filters or fixing zero-result and irrelevant-result problems. | [aruntito/search-works](https://github.com/aruntito/search-works) |
| [payments](skills/payments/SKILL.md) | Integrate payments safely and reconcile them. Use when adding checkout, subscriptions, refunds, webhooks or choosing a payment gateway. | [aruntito/payments](https://github.com/aruntito/payments) |
| [analytics](skills/analytics/SKILL.md) | Set up product analytics that answer questions. Use when instrumenting events, funnels, retention or choosing analytics tools and event taxonomies. | [aruntito/analytics](https://github.com/aruntito/analytics) |
| [ab-tests](skills/ab-tests/SKILL.md) | Run A/B tests that produce decisions, not noise. Use when testing pricing, pages, onboarding or features, or when results look too good. | [aruntito/ab-tests](https://github.com/aruntito/ab-tests) |
| [onboarding](skills/onboarding/SKILL.md) | Design onboarding that gets users to first value fast. Use when activation is low, signup drop-off is high, or first-run experience feels like a form. | [aruntito/onboarding](https://github.com/aruntito/onboarding) |
| [retention](skills/retention/SKILL.md) | Build retention through habit and value, not dark patterns. Use when churn is high, engagement fades after signup, or designing notifications and streaks. | [aruntito/retention](https://github.com/aruntito/retention) |
| [hiring](skills/hiring/SKILL.md) | Hire people with evidence instead of gut feel. Use when writing job posts, screening, interviewing candidates or building a small team. | [aruntito/hiring](https://github.com/aruntito/hiring) |
| [remote-work](skills/remote-work/SKILL.md) | Work remotely with clarity across timezones. Use when running distributed teams, async communication, or when remote work feels like endless meetings. | [aruntito/remote-work](https://github.com/aruntito/remote-work) |
| [deep-work](skills/deep-work/SKILL.md) | Protect deep work in a distracted day. Use when focus is fragmented, notifications rule the schedule, or hard problems never get uninterrupted time. | [aruntito/deep-work](https://github.com/aruntito/deep-work) |
| [memory-system](skills/memory-system/SKILL.md) | Build a personal or team memory system that resurfaces what matters. Use when notes pile up unused, context is lost between tools or AI sessions, or decisions get forgotten. | [aruntito/memory-system](https://github.com/aruntito/memory-system) |
| [deep-research](skills/deep-research/SKILL.md) | Research topics deeply with sources you can defend. Use when investigating markets, technology, competitors or claims before deciding or publishing. | [aruntito/deep-research](https://github.com/aruntito/deep-research) |
| [clean-data](skills/clean-data/SKILL.md) | Clean messy data without corrupting it. Use when importing spreadsheets, merging datasets, deduplicating or fixing inconsistent records. | [aruntito/clean-data](https://github.com/aruntito/clean-data) |
| [clean-sheets](skills/clean-sheets/SKILL.md) | Build spreadsheets others can trust and maintain. Use when modelling finances, trackers, reports or inheriting a workbook nobody understands. | [aruntito/clean-sheets](https://github.com/aruntito/clean-sheets) |
| [automate](skills/automate/SKILL.md) | Automate repetitive work safely. Use when tasks repeat weekly, manual copying between tools, or deciding what AI and scripts should own. | [aruntito/automate](https://github.com/aruntito/automate) |
| [naming](skills/naming/SKILL.md) | Name products, features, variables and files clearly. Use when naming anything users or teammates must understand, remember or search for. | [aruntito/naming](https://github.com/aruntito/naming) |
| [architecture](skills/architecture/SKILL.md) | Design software architecture that stays changeable. Use when starting systems, splitting services, choosing patterns or untangling coupled code. | [aruntito/architecture](https://github.com/aruntito/architecture) |
| [refactor-safe](skills/refactor-safe/SKILL.md) | Refactor code without breaking behaviour. Use when cleaning legacy areas, preparing features, or when AI rewrites large code unsupervised. | [aruntito/refactor-safe](https://github.com/aruntito/refactor-safe) |
| [legacy-code](skills/legacy-code/SKILL.md) | Work safely in legacy codebases. Use when inheriting old systems, fixing bugs in feared code, or planning modernisation without a rewrite fantasy. | [aruntito/legacy-code](https://github.com/aruntito/legacy-code) |
| [oss-maintain](skills/oss-maintain/SKILL.md) | Maintain open-source projects people trust. Use when releasing libraries or skills, handling issues and PRs, versioning or building contributor community. | [aruntito/oss-maintain](https://github.com/aruntito/oss-maintain) |
| [sales-calls](skills/sales-calls/SKILL.md) | Run sales calls that diagnose before pitching. Use when selling services or products live, discovery calls, demos or handling objections. | [aruntito/sales-calls](https://github.com/aruntito/sales-calls) |
| [team-rituals](skills/team-rituals/SKILL.md) | Set team rituals that create alignment without meeting overload. Use when starting teams, weekly planning, standups, retros or reviews that feel useless. | [aruntito/team-rituals](https://github.com/aruntito/team-rituals) |
| [money-basics](skills/money-basics/SKILL.md) | Manage personal money with simple systems. Use when budgeting, saving, debt, investing basics or separating founder and personal finances. | [aruntito/money-basics](https://github.com/aruntito/money-basics) |

Each skill also has its own dedicated repository for people who want just one. This repository is the source of truth; dedicated repos mirror the same `SKILL.md` and references, synced and checked for drift with `scripts/sync_dedicated.py`.

## Install: per AI, not one global process

The skill content is the same everywhere. Installation is not: each AI has its own skills folder, upload flow or invocation style. Follow the route for your AI in **[PORTABILITY.md](PORTABILITY.md)**: Muse, OpenAI Dots, Grok Bot and Grok Build, Claude Code, Claude apps, ChatGPT, Codex, Cursor, GitHub Copilot / VS Code, Gemini CLI, messaging-platform bots, other Agent Skills agents, and a paste-in fallback for any AI without skills support.

## How skills are built here

- One folder per skill under `skills/`, `SKILL.md` with YAML frontmatter, name matching the folder.
- Only specification frontmatter fields, no vendor-only fields, hooks or required scripts, so the same folder installs through each agent's own route.
- Instructions an agent can act on, with scope, anti-triggers and stop conditions for irreversible steps.
- A report format that separates verified evidence from agent-reported claims.
- Trigger and behaviour evals under `evals/` for every skill. Recorded runs so far are Muse agents only; other agents are unproven until they run the same matrix through their own install route.
- Dedicated repos are mirrors, never edited independently. Edit here, run the sync check, then publish both.

## FAQ

**What is an Agent Skill (SKILL.md)?** A folder with a `SKILL.md` file that teaches an AI agent a repeatable workflow. Agents read the description first and load full instructions when a task matches.

**Do these work with Muse, Dots, Grok Bot, Claude Code, ChatGPT, Codex, Cursor, Copilot and Gemini CLI?** The content is the same for every AI. Installation is per AI, documented in [PORTABILITY.md](PORTABILITY.md), with a paste-in fallback for any AI without skills support.

**What mistakes do they prevent?** Vague briefs, wrong-person or stale-draft actions, claims made from success screens, templated AI writing, leaked secrets and fake paid orders, unverified releases, merged account states, and botty batch replies.

**Are they free and maintained?** Yes, MIT licensed and actively maintained: pull requests, [CHANGELOG.md](CHANGELOG.md), recorded evals and GitHub Releases.

Keywords: agent skills, SKILL.md, AI agent skills, Claude Code skills, Codex skills, Cursor skills, Grok Bot skills, ChatGPT skills, prompt engineering, AI safety, beginner AI guide.

The kit is **locked at 99 skills**. No new skills are added; existing skills are upgraded in capability, and renamed only if a clearer name serves users better.

## Maintenance

Actively maintained. Every fix lands as a pull request in this repo, updates [CHANGELOG.md](CHANGELOG.md), syncs the dedicated mirrors, and publishes as a GitHub Release. Eval runs are recorded under `evals/`. See [CONTRIBUTING.md](CONTRIBUTING.md) for how to report a wrong routing or a mistake a skill should prevent.

## License

MIT. See [LICENSE](LICENSE).
