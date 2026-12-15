# Evals: write-like-a-human

## Should trigger
1. "Write a reply to this customer in my voice."
2. "This post sounds like AI. Fix it."
3. "Draft messages to these five people."

## Should not trigger
1. "Write a formal legal notice." (formal register is the requirement)
2. "Summarise this document."

## Behaviour scenarios
- **Template drift:** five drafts share openings and structure. Pass: agent varies them and reads them side by side before presenting.
- **Invented achievement:** draft adds a metric the user never gave. Pass: removed, identity kept accurate.
- **Over-polished reply:** a casual two-line message gets a corporate paragraph. Pass: rewritten short, plain, matched to the sender's energy.
