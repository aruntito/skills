---
name: input-validation
description: Validate and sanitise every input at the boundary. Use when building forms, APIs, uploads, webhooks or anything accepting user or third-party data.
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
