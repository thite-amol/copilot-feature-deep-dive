---
description: Documentation guidelines — load when writing or reviewing README files, PR descriptions, changelog entries, or ADRs.
---

# Documentation Guidelines

## General Principles

- Write PR descriptions following the template in `.github/prompts/prepare-pr.prompt.md` (Jira ticket, summary, changes, tests, risk, rollback, reviewer checklist).
- Keep README sections focused: purpose, prerequisites, setup, running locally, running tests, project structure.
- Do not duplicate information already expressed in code (e.g., don't mirror Pydantic `Field` descriptions in prose docs).
- Use plain language; avoid jargon unless the audience is exclusively developers familiar with the stack.

## README Structure

Every README should follow this order:
1. **One-line description** — what the project does
2. **Prerequisites** — Python version, required tools
3. **Setup** — clone, create venv, then install:
   ```bash
   pip install -r requirements.txt
   pip install -r dev-requirements.txt
   pip install -e .
   ```
4. **Running locally** — `uvicorn src.main:app --reload`
5. **Running tests** — `pytest` (flags come from `pyproject.toml addopts`)
6. **Project structure** — directory tree with one-line annotations
7. **Commit and branch conventions** — `TODO-<id>: <description>`

## PR Descriptions

Every PR must include:
- **Jira ticket ID** and link
- **Summary** — one paragraph explaining *what* changed and *why*
- **Changes** — bullet list of files modified with brief annotation
- **Tests** — confirmation that `pytest` and `pre-commit` pass
- **Risk** — what could go wrong
- **Rollback plan** — how to revert safely
- **Reviewer checklist** — specific things reviewers should verify

Use the `prepare-pr` prompt: `Ctrl+Shift+P` → **Chat: Use Prompt** → `prepare-pr`.

## Changelog (CHANGELOG.md)

Use [Keep a Changelog](https://keepachangelog.com/) format:

```markdown
## [Unreleased]
### Added
- Short description of new feature (TODO-42)

### Changed
- Short description of change

### Fixed
- Short description of bug fix
```

Group entries under: `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed`, `Security`.
