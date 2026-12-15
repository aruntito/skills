# Submission state ledger

One row per platform and item. A state is only entered with its evidence.

| Platform | Item | State | Evidence | Next action | Owner |
| --- | --- | --- | --- | --- | --- |
| Example Directory | Company profile | Pending review | Confirmation email, 2026-01-04 | Wait for review outcome | Platform |
| Example Magazine | Founder interview pitch | Submitted | Submission reference #1234 | One follow-up after 10-14 days | Agent |
| Example Blog | Launch article | Scheduled | Platform schedule list, 2026-01-10 09:00 IST | Verify live after publish time | Agent |
| Example Profile Site | Founder profile | Verified live | Public URL checked signed out | None | - |

States, in order. Never skip or merge them:

1. **Not started** - no account or draft yet.
2. **Account created** - account exists; nothing submitted.
3. **Draft ready** - exact copy approved by the owner, not yet sent.
4. **Submitted** - sent, with a reference number or confirmation message.
5. **Pending review** - the platform or editor confirmed it is in review.
6. **Scheduled** - visible in the platform's own schedule list, with timezone.
7. **Published** - a public URL exists.
8. **Verified live** - the public URL was opened and checked as a visitor.
9. **Unconfirmed** - outcome unknown; check before any resubmit.
10. **Blocked** - named blocker and the one action only the owner can take.

Rules:

- Evidence column is mandatory for submitted and later states. No evidence, no state.
- Counts in reports are per state, never one blended progress number.
- Self-published, syndicated and earned coverage are labelled as what they are.
