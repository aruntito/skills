---
name: accessible-by-default
description: Build accessible interfaces from the start. Use when creating UI, forms, content or documents, checking contrast, keyboard use, labels and screen-reader behaviour.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Accessible By Default

Accessibility retrofitted is expensive. Accessibility by default is mostly just correct markup.

## The method

1. **Semantic HTML first:** buttons are buttons, links are links, headings in order.
2. Every input has a visible label; errors are text, not colour alone.
3. Contrast passes WCAG AA; focus is visible and order makes sense.
4. **Full keyboard path:** everything reachable, operable and escapable without a mouse.
5. Alt text describes purpose; decorative images are marked decorative.
6. Touch targets at least 44px; text survives 200 percent zoom.

## Rules

- Test with keyboard only and a screen reader pass before calling UI done.
- Accessibility and SEO read the same structure; both win.
- Teach the reflex: semantics, labels, contrast, keyboard.
