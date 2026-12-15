# Approval batch and send ledger

## Presenting drafts for approval

Group by thread state. One block per person, exact wording, nothing sent yet.

```markdown
## New replies (3)

**Person A** - last said: "Shared my project repo, would love feedback"
Draft: "Read through it. The retry logic is solid, the README undersells it though. What made you pick that queue design?"

**Person B** - last said: "Are you hiring interns?"
Draft: "Not hiring right now, so I can't promise a role. Happy to look at your profile and point you to teams that are, if that helps. What stack are you strongest in?"

## Held for review (1)
New arrival during drafting. Draft prepared, not part of this approval.
```

The owner can approve all, approve some, edit, or drop individual drafts. An edited draft is a new draft and needs its own approval.

## Send ledger

One row per thread, updated as the batch sends.

| Person | Thread verified | Draft approved | Sent | Verified in thread | Once-only points made |
| --- | --- | --- | --- | --- | --- |
| Person A | Yes | Exact text | Yes | Yes | - |
| Person B | Yes | Exact text | Skipped, already answered | - | Not hiring, said once |
| Person C | Yes | Held for review | No | - | - |

Report counts per outcome: sent, skipped, held, failed. Name the next person or thread so the next batch resumes without repeats.
