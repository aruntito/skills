---
name: reply-batch
description: "Draft and send batches of inbox replies in the owner's own voice, with exact-draft approval before any send. Use when many message threads need replies or first messages at once, each read in full, varied per person, and verified in its own thread after sending. Covers read every thread fully; varied human drafts; exact approval before send; verify each thread. For anyone doing reply batch with an AI agent who wants it right first time."
license: MIT
metadata:
  author: Arun Dharavath
  version: "1.4.0"
---

# Batch Message Replies

A batch is many individual conversations, not one message sent many times. Every draft is written for one person, approved exactly as written, and verified in that person's thread.

## The method

1. Confirm scope and authority: owner's own inbox only, exact drafts approved before any send.
2. Read each thread in full and verify who it belongs to before drafting.
3. Draft in the owner's voice, varied per person, answering each person's actual main point first.
4. Approve, send and verify as a batch, confirming each message appears in its own thread.

## Scope and authority

- Work only in the owner's own accounts and inbox. Never impersonate another person, and never message people who have asked not to be contacted.
- This skill is for replying to people and for first messages with a legitimate, specific reason to contact that person. It is not for bulk unsolicited outreach, spam, or evading a platform's messaging limits. Respect platform rules and rate limits; pacing is for accuracy and account safety, never for detection evasion.
- Show the exact drafts for approval before sending, every time. Approval covers only the wording shown; a changed draft needs fresh approval. New arrivals during a batch get drafts held for review, never added to an approved send.
- Never promise a job, role, payment, meeting or outcome the owner has not approved.
- Do not use this skill for a single message, or for public posts and comments governed by a publishing workflow.

## Read each thread before drafting

- Read the full latest thread for every person before drafting, including attachments they shared. Never draft from an inbox headline, a profile summary or memory of an earlier batch.
- Verify who the thread belongs to before drafting and again before sending. Similar names are different people; a message in the wrong thread damages the owner's identity with both people.
- Note what has already been said in that thread, especially any point that should be made only once. Repeating a refusal, a limitation or an offer of help in later replies raises hopes or reads as a script.
- Check for new arrivals while a batch is being drafted and again before sending. Draft replies for the new threads too, but hold them for the owner's review.
- Match the language the person themselves used. Default to the owner's normal language for that platform; switch only when the person switches, and never guess a language from a name or location.
- Pace profile opens and sends instead of bulk opening profiles. Stop the batch at the first platform restriction or rate warning and report where it stopped.

## Draft in the owner's voice, varied per person

- Answer the person's actual main point first, before any follow-up question.
- Match each person's length, tone, energy and mood. A short or dry reply gets a short reply, and a warm or detailed one can carry more.
- Write plain human words with contractions, specific to that person and thread. Avoid corporate phrasing, templates, generic praise and repeated openings. Never open every reply the same way.
- Rotate wording, grammar and sentence formation across the whole batch. Read the drafts side by side before showing them, since near-identical lines to different people read as mass outreach even when each one looks fine alone.
- Ask one genuine question that follows from what they actually shared, such as their project, studies or work situation. When they shared a resume, profile or project and ask for feedback, read it and give specific suggestions instead of general encouragement. Never re-ask a question they already answered.
- State a limitation once per thread where it is relevant, then change topic and keep the conversation moving.
- Protect the owner's public identity in every draft. Do not make them sound smaller, salesy, desperate or more senior or junior than they are, and do not invent facts about their work to fill a reply.
- Draft a small first batch and get the voice approved before scaling to the full inbox. Voice corrections on five drafts are cheaper than on fifty.

## Approve, send and verify as a batch

- Present drafts grouped so the owner can approve, edit or drop individual replies. Use [references/approval-batch.md](references/approval-batch.md) for the presentation and ledger format.
- Re-read each thread immediately before its send. Skip or redraft any reply the person has already answered, moved past or made stale while the batch waited.
- Send each approved reply once, to the verified thread, and confirm it appears there. A send action without the message visible in the thread is unconfirmed, not sent.
- Report sent, skipped, held for review and failed as separate counts, with the next thread or person named so the next batch resumes without repeats.
- Keep a per-thread record of what was sent and which once-only points were already made. The next batch starts from that record, not from a fresh read of headlines.
- Split a large batch by thread state, such as new replies, first messages and stale threads, so approval and send counts stay clean for each kind.

## Operator reflex

Read each thread fully, draft in the person's voice with varied wording, show exact drafts for approval, verify thread heading before every send, hold new arrivals.

## When to use this

Use reply-batch when many message threads need replies or first messages at once, each read in full, varied per person, and verified in its own thread after sending. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.


## What, why, who, how

**What:** Draft and send batches of inbox replies in the owner's own voice, with exact-draft approval before any send.

**Why:** A batch is many individual conversations, not one message sent many times. Every draft is written for one person, approved exactly as written, and verified in that person's thread. Without this skill, the work usually fails in the predictable ways listed under anti-patterns, and the failure is discovered late, when fixing it costs the most.

**Who:** Anyone doing this work with an AI agent, especially when many message threads need replies or first messages at once, each read in full, varied per person, and verified in its own thread after sending, plus the agent itself, which needs the guardrails written down. If you already do this well, use it as the checklist that catches the skipped step.

**How:** Work the 4 method steps above in order, starting with: confirm scope and authority: owner's own inbox only, exact drafts approved before any send. Keep the evidence each step produces; the next step depends on it.

**When:** Use it when many message threads need replies or first messages at once, each read in full, varied per person, and verified in its own thread after sending. Earlier is cheaper: corrections get harder and more expensive after launch, sending, merging or publishing.

**Where:** Inside each recipient's own thread, under the correct name, with the approval ledger beside it showing sent, skipped, and held counts. A message visible in the right conversation is the proof, not a send button having been pressed.

**Why yes:** Because work only in the owner's own accounts and inbox. Never impersonate another person, and never message people who have asked not to be contacted, and this method is built to catch exactly that before it reaches a user, customer or teammate.

**Why not:** One familiar message needs no batch process at all. Across many threads, shortening the full read or the exact-draft approval risks the wrong person, a repeated once-only point, or an unapproved promise, and none of those can be unsent.

## Diagram

```mermaid
flowchart TD
    S0["Confirm scope and authority: owner's own inbox only, exact drafts approved before any send"] --> S1["Read each thread in full and verify who it belongs to before drafting"] --> S2["Draft in the owner's voice, varied per person, answering each person's actual main point first"] --> S3["Approve, send and verify as a batch, confirming each message appears in its own thread"]
```

Read it top to bottom. Each box in reply batch must leave evidence the next box can trust. Stuck on a box means stop and name the gap, not skip it.

## Worked example

Scenario: you are many message threads need replies or first messages at once, each read in full, varied per person, and verified in its own thread after sending. A careful run:

1. Confirm scope and authority: owner's own inbox only, exact drafts approved before any send..
2. Read each thread in full and verify who it belongs to before drafting..
3. Draft in the owner's voice, varied per person, answering each person's actual main point first..
4. Approve, send and verify as a batch, confirming each message appears in its own thread..

The output is the reply-batch result plus its evidence trail: checked, changed, still uncertain, and what happens next.

## Anti-patterns this prevents

- Work only in the owner's own accounts and inbox. Never impersonate another person, and never message people who have asked not to be contacted.
- This skill is for replying to people and for first messages with a legitimate, specific reason to contact that person. It is not for bulk unsolicited outreach, spam, or evading a platform's messaging limits. Respect platform rules and rate limits; pacing is for accuracy and account safety, never for detection evasion.
- Show the exact drafts for approval before sending, every time. Approval covers only the wording shown; a changed draft needs fresh approval. New arrivals during a batch get drafts held for review, never added to an approved send.
- Never promise a job, role, payment, meeting or outcome the owner has not approved.
- Do not use this skill for a single message, or for public posts and comments governed by a publishing workflow.
- Read the full latest thread for every person before drafting, including attachments they shared. Never draft from an inbox headline, a profile summary or memory of an earlier batch.
- Verify who the thread belongs to before drafting and again before sending. Similar names are different people; a message in the wrong thread damages the owner's identity with both people.
- Note what has already been said in that thread, especially any point that should be made only once. Repeating a refusal, a limitation or an offer of help in later replies raises hopes or reads as a script.
- Check for new arrivals while a batch is being drafted and again before sending. Draft replies for the new threads too, but hold them for the owner's review.
- Match the language the person themselves used. Default to the owner's normal language for that platform; switch only when the person switches, and never guess a language from a name or location.
- Pace profile opens and sends instead of bulk opening profiles. Stop the batch at the first platform restriction or rate warning and report where it stopped.
- Answer the person's actual main point first, before any follow-up question.
- Match each person's length, tone, energy and mood. A short or dry reply gets a short reply, and a warm or detailed one can carry more.
- Write plain human words with contractions, specific to that person and thread. Avoid corporate phrasing, templates, generic praise and repeated openings. Never open every reply the same way.
- Rotate wording, grammar and sentence formation across the whole batch. Read the drafts side by side before showing them, since near-identical lines to different people read as mass outreach even when each one looks fine alone.
- Ask one genuine question that follows from what they actually shared, such as their project, studies or work situation. When they shared a resume, profile or project and ask for feedback, read it and give specific suggestions instead of general encouragement. Never re-ask a question they already answered.
- State a limitation once per thread where it is relevant, then change topic and keep the conversation moving.
- Protect the owner's public identity in every draft. Do not make them sound smaller, salesy, desperate or more senior or junior than they are, and do not invent facts about their work to fill a reply.
- Draft a small first batch and get the voice approved before scaling to the full inbox. Voice corrections on five drafts are cheaper than on fifty.
- Present drafts grouped so the owner can approve, edit or drop individual replies. Use [references/approval-batch.md](references/approval-batch.md) for the presentation and ledger format.
- Re-read each thread immediately before its send. Skip or redraft any reply the person has already answered, moved past or made stale while the batch waited.
- Send each approved reply once, to the verified thread, and confirm it appears there. A send action without the message visible in the thread is unconfirmed, not sent.
- Report sent, skipped, held for review and failed as separate counts, with the next thread or person named so the next batch resumes without repeats.
- Keep a per-thread record of what was sent and which once-only points were already made. The next batch starts from that record, not from a fresh read of headlines.
- Split a large batch by thread state, such as new replies, first messages and stale threads, so approval and send counts stay clean for each kind.

## Finish checklist

- [ ] Confirm scope and authority: owner's own inbox only, exact drafts approved before any send
- [ ] Read each thread in full and verify who it belongs to before drafting
- [ ] Draft in the owner's voice, varied per person, answering each person's actual main point first
- [ ] Approve, send and verify as a batch, confirming each message appears in its own thread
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

Checklist items to pass: 7. Description length: 440 characters, written to trigger this skill and not its neighbours.

Plain rule for reply batch: pay the small cost early and in the open. Late fixes are rushed, private and expensive.

## Quick start

In one line: Draft and send batches of inbox replies in the owner's own voice, with exact-draft approval before any send.

Start here: Confirm scope and authority: owner's own inbox only, exact drafts approved before any send.

You need before starting: the actual reply batch request in writing, who it affects, access to the system or document involved, and permission for anything that sends, publishes, pays or deletes.

You get at the end: the reply batch work finished, proof it was checked live, open risks named in plain words, and one clear next step.

## Do and do not

| Do | Do not |
| --- | --- |
| Start with: Confirm scope and authority: owner's own inbox only, exact drafts approved before any send | Jump straight to the visible output |
| Name uncertainty plainly | Invent facts, numbers or history |
| Verify the live result | Trust a success screen or a memory |
| Finish with: Approve, send and verify as a batch, confirming each message appears in its own thread | Call it done on a success screen |

## Common mistakes

- Rushing past step 1 (confirm scope and authority: owner's own inbox only, exact drafts approved before any send.) because the output already looks finished.
- Rushing past step 2 (read each thread in full and verify who it belongs to before drafting.) because the output already looks finished.
- Rushing past step 3 (draft in the owner's voice, varied per person, answering each person's actual main point first.) because the output already looks finished.

## If it goes wrong

Stop before the damage spreads. For reply-batch, first protect what cannot be recreated: data, money, trust, or the other person's time. Then state plainly what happened, fix the smallest cause, redo the failed step (confirm scope and authority: owner's own inbox only, exact drafts approved before any send), and verify the live result again before saying it is fixed.

## Questions people ask

**Is this overkill for small work?** If the work touches reply batch and anyone else sees the result, no. For a private draft nobody will act on, do step one (confirm scope and authority: owner's own inbox only, exact drafts approved before any send) and the final check only.

**What if a step cannot be done?** Say which step, why, and what risk remains. For reply-batch, the risky gap is usually: work only in the owner's own accounts and inbox. Never impersonate another person, and never message people who have asked not to be contacted.

**How do I know it worked?** The last step is done and evidenced: approve, send and verify as a batch, confirming each message appears in its own thread. If you cannot point to that evidence, it is not done yet.

## Trigger phrases

Use reply-batch when the request sounds like: "this work comes up", "help me with reply batch", or any task where skipping confirm scope and authority: owner's own inbox only, exact drafts approved before any send would cause rework. If none of those match, another skill probably owns it.

## Output format

Report in this order: what was done, evidence checked, what is still uncertain, next step and owner. For reply-batch, the evidence must cover the final step: approve, send and verify as a batch, confirming each message appears in its own thread.

## Before and after

Before: confirm scope and authority: owner's own inbox only, exact drafts approved before any send skipped, output looks finished, mistakes surface late.
After reply-batch: approve, send and verify as a batch, confirming each message appears in its own thread is evidenced, uncertainty named early, anyone can check it in minutes.

## Related skills

Pair reply-batch with brief-first when the request is vague, think-first before you act, and verify-first before you claim it is done.
