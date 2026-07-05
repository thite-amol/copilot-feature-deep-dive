---
name: review-domain-implementation
description: 'Review a domain feature implementation for correctness and PR-readiness. Use when: checking if code is ready for PR, reviewing endpoint implementation, validating architecture against project standards, verifying test coverage is complete, auditing HTTP status codes, confirming schema validation rules are applied.'
argument-hint: 'Which domain, file, or endpoint should I review? (leave blank to review all changed files)'
---

# Review Domain Implementation

## Purpose

Perform a structured review of a domain feature implementation against this project's
architecture rules, acceptance criteria, and quality standards.

Use this skill before opening a pull request, or when asked to validate that an
implementation is correct and complete.

## Procedure

### Step 1 — Identify Scope

- If a specific file, domain, or endpoint was named, focus the review there.
- Otherwise review all of: `src/{domain}/`, `tests/{domain}/`, `src/api/v1/router.py`, and `src/main.py`.

### Step 2 — Load the Review Checklist

Open and follow the [project review checklist](./references/review-checklist.md).
Work through every section in order.

### Step 3 — Inspect Each File

For each file in scope, check:

| File | What to Verify |
|------|----------------|
| `src/{domain}/models.py` | All required fields present, correct SQLAlchemy types, `created_at`/`updated_at` defaults |
| `src/{domain}/schemas.py` | `_RequestBase` base class, `Field` constraints, `response_model` classes use `from_attributes=True` |
| `src/{domain}/router.py` | Thin handlers, correct status codes, `APIRouter(prefix="/v1/{domain}")`, delegates to service, registered in `src/api/v1/router.py` |
| `src/{domain}/service.py` | Business logic only — no SQL, raises domain exceptions for error cases |
| `src/{domain}/repository.py` | All SQL/ORM here only — no business logic |
| `src/{domain}/exceptions.py` | Exceptions extend `AppError(HTTPException)` from `src/exceptions.py` |
| `tests/{domain}/test_router.py` | AAA structure, isolated async DB, both happy and unhappy paths covered |

### Step 4 — Report Findings

For each issue found, report:
- **File + line** (if known)
- **Rule violated** (reference the checklist section)
- **Suggested fix**

If no issues are found, confirm: "Implementation is PR-ready ✓"

### Step 5 — Suggest Next Steps

After the review:
- If issues found → describe fixes needed.
- If clean → suggest running `pytest` and `pre-commit run --all-files`, then use the `prepare-pr` prompt.
