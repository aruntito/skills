---
name: devops-basics
description: Run infrastructure simply and reliably. Use when setting up servers, environments, deploys, domains, SSL or when ops is manual and fragile.
license: MIT
metadata:
  author: Arun Dharavath
  version: "0.1.0"
---

# Devops Basics

Boring infrastructure is a compliment. Automate the repeatable, document the rest.

## The method

1. Environments separated: dev, staging, production with separate secrets and data.
2. Deploys automated from git with rollback one step.
3. Infrastructure described in code or runbooks, never only in one head.
4. Backups automated and restore tested.
5. domains and SSL expiry monitored.
6. Least privilege access.
7. production changes logged with who and why.

## Rules

- Manual production edits are incidents waiting for a witness.
- If only one person can deploy, that is the risk.
- Teach the reflex: automated deploy, tested restore, logged changes.
