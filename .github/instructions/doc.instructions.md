---
description: Documentation guidelines — load when writing or reviewing README files, PR descriptions, changelog entries, or ADRs.
---

# Documentation Guidelines

- Write PR descriptions following the template in `.github/prompts/prepare-pr.prompt.md` (Jira ticket, summary, changes, tests, risk, rollback, reviewer checklist).
- Keep README sections focused: purpose, prerequisites, setup, running locally, running tests, project structure.
- Do not duplicate information already expressed in code (e.g., don't mirror Pydantic `Field` descriptions in prose docs).
- Use plain language; avoid jargon unless the audience is exclusively developers familiar with the stack.