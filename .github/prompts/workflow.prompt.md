---
name: workflow
description: End-to-end development workflow — Jira → plan/implement → test → pre-commit → PR.
agent: agent
---

# Development Workflow

This prompt orchestrates the full development cycle for a Jira ticket.

## Step 1 — Read the Jira Ticket

Open the Jira ticket in VS Code using the Atlassian Jira extension.

Paste the ticket ID or full ticket content below:

```
{{input}}
```

If you only have a ticket ID (e.g. `TODO-42`), use the Jira extension sidebar to
open it and copy the full description here.

## Step 2 — Choose a Mode

Select the mode that matches your intent:

| Mode | When to use | Agent to invoke |
|---|---|---|
| **Plan** | Ticket is new; you want an implementation plan before touching code | Use the `planner` agent |
| **Implement** | Plan is approved; ready to write code | Use the `fastapi-implementer` agent |

> Tip: Run the `analyze-jira-ticket` prompt first if the ticket is complex or
> ambiguous. Switch to the `fastapi-implementer` agent once the plan is agreed.

---

## Step 3 — Implement (fastapi-implementer)

When using the `fastapi-implementer` agent:

1. Read `copilot-instructions.md` for project architecture.
2. Read `.github/instructions/` for coding standards (python, fastapi, docstring, tests).
3. Inspect existing code in `src/` for patterns before writing new code.
4. Implement the smallest correct change.
5. Write or update tests in `tests/` following `tests.instructions.md`.

---

## Step 4 — Verify Locally

After implementation, run the following commands in order and fix any failures
before proceeding:

```bash
# 1. Run tests (options come from pyproject.toml addopts)
pytest

# 2. Run all pre-commit hooks (ruff lint, ruff format, mypy, file hygiene)
pre-commit run --all-files
```

If `pre-commit run --all-files` fails:
- Use the `fix-precommit` prompt, passing the pre-commit output as `{{input}}`.
- Re-run `pre-commit run --all-files` until it passes cleanly.

---

## Step 5 — Create a Pull Request

Once tests and pre-commit are green:

1. Commit your changes with a message referencing the Jira ticket:
   ```
   TODO-<id>: <short description>
   ```
2. Push the branch.
3. Use the `prepare-pr` prompt to generate the PR description.
4. Use the GitHub Pull Request extension (`@github`) to open the PR, or run:
   ```bash
   gh pr create --fill
   ```

---

## Quick Reference — Command Cheatsheet

```bash
# Install project and dev dependencies (first time)
pip install -r requirements.txt
pip install -r dev-requirements.txt
pip install -e .
pre-commit install

# Run tests
pytest

# Run pre-commit manually
pre-commit run --all-files

# Create PR via GitHub CLI
gh pr create --fill
```
