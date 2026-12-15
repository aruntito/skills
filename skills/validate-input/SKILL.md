---
name: validate-input
description: Validate and sanitise every input at the boundary. Use when building forms, APIs, uploads, webhooks or anything accepting user or third-party data. Covers: validate type, length, range and format server-side; allowlist over blocklist; parameterise queries always; uploads. For founders, builders, creators and teams using Muse, ChatGPT, Codex, Cursor, Grok Bot or any AI agent who want the result done right first time, without the common mistakes, rework, lost trust or wasted money.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Input Validation

All input is hostile until proven otherwise, including from your own frontend.

## The method

1. Validate type, length, range and format server-side; client checks are UX, not security.
2. Allowlist over blocklist: define what is valid, reject everything else.
3. Parameterise queries always; never build SQL, shell or HTML by string mixing.
4. Uploads: check type by content, cap size, rename files, serve from isolated storage.
5. Encode output for its context: HTML, URL, JSON each have different rules.
6. Fail closed with a plain error; never partially process invalid input.

## Rules

- The frontend is a suggestion; the server is the law.
- Injection bugs are validation bugs wearing a costume.
- Teach the reflex: allowlist at the boundary, encode on output.

## When to use this

Use validate-input when when building forms, APIs, uploads, webhooks or anything accepting user or third-party data. Do not use it as a substitute for the specialist skill that owns the actual task; this skill governs how the work is approached, checked and finished.

## Diagram

```mermaid
flowchart TD
    S0["Validate type length range and format serv"] --> S1["Allowlist over blocklist"] --> S2["Parameterise queries always"] --> S3["Uploads"] --> S4["Encode output for its context"] --> S5["Fail closed with a plain error"]
```

Read the diagram top to bottom: each box must produce evidence the next box can rely on. If a box cannot be completed honestly, stop there and say what is missing instead of skipping ahead.

## Worked example

A realistic run looks like this, in order:

1. Validate type, length, range and format server-side; client checks are UX, not security.
2. Allowlist over blocklist: define what is valid, reject everything else.
3. Parameterise queries always; never build SQL, shell or HTML by string mixing.
4. Uploads: check type by content, cap size, rename files, serve from isolated storage.
5. Encode output for its context: HTML, URL, JSON each have different rules.
6. Fail closed with a plain error; never partially process invalid input.

The output is not just the final artefact. It is the artefact plus the evidence trail: what was checked, what changed, what remains uncertain, and what the next owner should do.

## Anti-patterns this prevents

- The frontend is a suggestion; the server is the law.
- Injection bugs are validation bugs wearing a costume.
- Teach the reflex: allowlist at the boundary, encode on output.

## Finish checklist

- [ ] Validate type length range and format serv
- [ ] Allowlist over blocklist
- [ ] Parameterise queries always
- [ ] Uploads
- [ ] Encode output for its context
- [ ] Fail closed with a plain error
- [ ] Result verified against the original request, not against effort spent
- [ ] Uncertainties and skipped checks named plainly
- [ ] Next step and owner clear
