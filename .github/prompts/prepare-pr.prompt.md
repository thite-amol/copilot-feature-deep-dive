---
name: prepare-pr
description: Generate a GitHub pull request description from current changes.
---

Generate a GitHub pull request description for the current changes.

Before writing the description:
1. Check the current branch name for the Jira ticket ID (e.g. `TODO-42-short-slug`).
2. Review the changed files (`git diff main...HEAD --name-only`).
3. Confirm that `pytest` and `pre-commit run --all-files` passed before submitting.

Include:

## Jira

- Ticket ID:
- Link:

## Summary

## Changes

## Tests

## Risk

## Rollback Plan

## Reviewer Checklist

- [ ] Code follows architecture rules in `copilot-instructions.md`
- [ ] Coding standards in `.github/instructions/` are satisfied
- [ ] All new public functions/classes have Google-style docstrings
- [ ] Tests added for every behavior change (happy + unhappy paths)
- [ ] `pytest` passes locally
- [ ] `pre-commit run --all-files` passes locally
- [ ] Branch name follows `TODO-<id>-<short-slug>` convention
- [ ] Commit messages follow `TODO-<id>: <description>` format

Use clear, concise engineering language.

---

After the description is ready, create the PR using the GitHub Pull Request
extension or run:

```bash
gh pr create --title "TODO-<id>: <summary>" --body-file pr-body.md
```
