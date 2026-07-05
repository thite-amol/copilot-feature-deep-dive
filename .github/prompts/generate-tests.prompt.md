---
name: generate-tests
description: Generate pytest coverage for a domain endpoint or feature.
agent: agent
argument-hint: "Which domain, file, or endpoint should tests be generated for? (e.g. 'src/auth/router.py' or 'the POST /v1/items endpoint')"
---

Generate or update pytest tests for the selected functionality.

Include:

1. Success case (happy path — HTTP 200/201)
2. Validation failure case (HTTP 422)
3. Not found case where applicable (HTTP 404)
4. Database persistence verification
5. Response schema verification (status code AND body shape)

Rules:

- Follow the AAA (Arrange → Act → Assert) pattern with blank-line separation.
- Name test functions as `test_<action>_<expected_outcome>` (e.g., `test_create_movie_returns_201`).
- Use isolated SQLite test database via `app.dependency_overrides`.
- Do not make tests order-dependent.
- Test Pydantic schema validation logic directly on the model class — do not use the HTTP client for field validator unit tests.
- Add a module-level docstring to the test file and Google-style docstrings to non-trivial fixtures.
