---
description: Create and format Python docstrings following Google's style guide conventions. Use this when writing or refactoring docstrings.
applyTo: "**/*.py"
---

# Google Python Docstring Style Guide

Reference: [Google Python Style Guide – Comments & Docstrings](https://google.github.io/styleguide/pyguide.html#38-comments-and-docstrings)

## Core Rules

- Use `"""` (three double-quotes) for all docstrings — never `'''`.
- Docstrings must be the **first statement** in modules, classes, and functions.
- Every public module, class, and function must have a docstring. Also required for any function that is non-trivial (>5 lines), contains non-obvious logic, or mutates state.
- One-line docstrings are allowed only for trivial, obvious functions.
- Multi-line docstrings follow this structure:
  1. **Summary line** — one sentence, max 80 characters, ends with punctuation.
  2. **Blank line** — always separates summary from body.
  3. **Optional description** — additional detail if needed.
  4. **Sections** — `Args:`, `Returns:`, `Raises:`, `Yields:`, `Attributes:` in that order.

## Module Docstrings

Place at the top of the file, before imports:

```python
"""One-line module summary, ending with a period.

Longer description if needed. Include a Typical usage example:
section if the module has a non-obvious entry point.

  foo = ExampleClass()
  result = foo.method()
"""

import os
```

## Function & Method Docstrings

```python
def fetch_data(url: str, timeout: int = 30) -> dict[str, Any]:
    """Fetch data from a remote API endpoint.

    Establishes an HTTP connection to the specified URL and retrieves
    JSON-formatted response data.

    Args:
        url: Complete HTTP(S) URL to fetch from.
        timeout: Maximum time to wait for response in seconds.

    Returns:
        Parsed JSON response as a dictionary.

    Raises:
        ValueError: If URL is malformed or empty.
        TimeoutError: If request exceeds timeout duration.
    """
```

### Section Rules

**Args:**
- One entry per parameter: `name: description.`
- Use hanging 2–4 space indent for multi-line descriptions (be consistent within the file).
- If code has type annotations, omit types from docstring. If not annotated, include types.
- List `*args` as `*args:` and `**kwargs` as `**kwargs:`.

**Returns:**
- One or two lines describing the return value.
- Omit if the function signature and summary make it obvious (e.g., trivial getters).
- For tuples: `A tuple (name1, name2), where name1 is …`

**Yields:**
- Describes the object returned by `next()` for generators.

**Raises:**
- List only exceptions that callers should expect from API violations.
- Do **not** document exceptions from programming mistakes (e.g., `TypeError` from wrong caller usage).

## Class Docstrings

```python
class ExampleClass:
    """Summary of what instances represent (not 'A class that…').

    Longer description if meaningful.

    Attributes:
        public_attr1: Description of public_attr1.
        public_attr2: Description including type info if not obvious.
    """

    def __init__(self, value: str):
        """Initialize the instance.

        Args:
            value: A string value to store.
        """
        self.value = value
```

- `Attributes:` documents **public, non-property** instance attributes.
- **For Pydantic models**, do not add an `Attributes:` section mirroring `Field` definitions — the `Field(description=...)` values are the single source of truth.
- Exception classes: summary is the condition, not "Raised when…"
  - Bad: `"""Raised when no more cheese is available."""`
  - Good: `"""No more cheese is available."""`

## Overridden Methods

If `@override` adds no new contract details, the docstring is optional:

```python
@override
def do_something(self):
    pass  # See base class
```

If behavior is refined:

```python
@override
def do_something(self):
    """See base class. Also handles async cleanup."""
```

## Internal Helpers and Validators

Keep docstrings to **one line** — they are not public API:

```python
@field_validator("url")
@classmethod
def validate_url(cls, v: str) -> str:
    """Reject URLs not starting with an allowed prefix."""
    ...
```

## Properties

Use the same style as attribute documentation — do not use "Returns the…" phrasing:

```python
@property
def butter_sticks(self) -> int:
    """The number of butter sticks we have."""
    return self._count
```

## Code Examples in Docstrings

Indent 2–4 spaces relative to docstring text:

```python
    Example:
      config = parse_config('/etc/app.conf')
      print(config['database.host'])
```

## Common Mistakes

| Mistake | Fix |
|---|---|
| Using `'''` | Always use `"""` |
| Docstring not first statement | Move to line 1 after `def`/`class` |
| Wrong section order | Follow: Args → Returns → Raises → Yields |
| Repeating type info already in annotations | Omit from `Args:`/`Returns:` |
| Documenting internal exceptions | Only document what callers should catch |
| Summary line over 80 chars | Keep it short and complete |
| Attributes: on Pydantic models | Use `Field(description=...)` instead |
