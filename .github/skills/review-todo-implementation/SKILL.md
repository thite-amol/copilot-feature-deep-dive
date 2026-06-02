---
name: review-todo-implementation
description: 'Review a Todo feature implementation for correctness and PR-readiness. Use when: checking if code is ready for PR, reviewing endpoint implementation, validating architecture against project standards, verifying test coverage is complete, auditing HTTP status codes, confirming schema validation rules are applied.'
argument-hint: 'Which file or endpoint should I review? (leave blank to review all)'
---

# Review Todo Implementation

## Purpose

Perform a structured review of a Todo feature implementation against this project's
architecture rules, acceptance criteria, and quality standards.

Use this skill before opening a pull request, or when asked to validate that an
implementation is correct and complete.

## Procedure

### Step 1 — Identify Scope

- If a specific file or endpoint was named, focus the review there.
- Otherwise review all of: `src/todos/`, `tests/todos/`, and `src/main.py`.

### Step 2 — Load the Review Checklist

Open and follow the [project review checklist](./references/review-checklist.md).
Work through every section in order.

### Step 3 — Inspect Each File

For each file in scope, check:

| File | What to Verify |
|------|----------------|
| `src/todos/models.py` | All 7 required fields present, correct types, `created_at`/`updated_at` defaults |
| `src/todos/schemas.py` | `title` min_length=1, `priority` Literal with default `"medium"`, `is_completed` defaults to `False`, `TodoResponse` has `from_attributes=True` |
| `src/todos/router.py` | Thin handlers, correct status codes (201/200/204/404), `APIRouter(prefix="/v1/todos")`, delegates to service |
| `src/todos/service.py` | Business logic only — no SQL, raises `TodoNotFound` for missing IDs |
| `src/todos/repository.py` | All SQL/ORM here only — no business logic |
| `src/todos/exceptions.py` | `TodoNotFound` defined, raised by service, caught by router as HTTP 404 |
| `tests/todos/test_router.py` | AAA structure, isolated DB, both happy and unhappy paths covered |

### Step 4 — Report Findings

For each issue found, report:
- **File + line** (if known)
- **Rule violated** (reference the checklist section)
- **Suggested fix**

If no issues are found, confirm: "Implementation is PR-ready ✓"

### Step 5 — Suggest Next Steps

After the review:
- If issues found → describe fixes needed.
- If clean → suggest running `pytest --tb=short -q` and `pre-commit run --all-files`, then use the `prepare-pr` prompt.
