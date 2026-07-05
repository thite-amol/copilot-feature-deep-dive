# FastAPI + GitHub Copilot — Development Template

> A production-ready cookiecutter for async FastAPI backends, pre-wired with the full GitHub Copilot customisation stack: instruction files, prompt templates, agents, skills, Docker, Makefile, and best-practice tooling (Ruff, mypy, pytest, pre-commit).

**Clone it. Rename it. Ship it.**

---

## What This Template Gives You

| Layer | What's included |
|-------|----------------|
| **Copilot customisation** | `copilot-instructions.md`, 5 instruction files, 5 prompt templates, 2 agents, 1 skill — ready to adapt |
| **FastAPI skeleton** | Domain-based `src/` structure, health endpoint, Todos domain as reference implementation |
| **Tooling** | Ruff (lint + format), mypy (type-check), pytest + coverage, pre-commit hooks |
| **Docker** | Multi-stage `Dockerfile` (non-root, health check), `docker-compose.yml` (SQLite or Postgres) |
| **Developer UX** | `Makefile`, `.vscode/` settings + extensions + launch configs, `.env.example` |
| **Feature deep-dive** | [COPILOT-FEATURES-GUIDE.md](COPILOT-FEATURES-GUIDE.md) — when to use each Copilot feature, pros/cons, decision flowchart |

---

## Two Ways to Use This Repository

### Mode 1 — Study

Browse the repository to understand how GitHub Copilot customisation works in practice. Every file in `.github/` is a commented, explained example of a real pattern.

Read [COPILOT-FEATURES-GUIDE.md](COPILOT-FEATURES-GUIDE.md) for the full feature reference.

### Mode 2 — Adapt (cookiecutter)

Use this as the starting point for your own FastAPI project. See [Adapting to Your Project](#adapting-to-your-project) below.

---

## Repository Structure

```
.copilotignore                        # Context filter — excludes secrets, venvs, binaries from Copilot
.env.example                          # Environment variable template (copy to .env)
Dockerfile                            # Multi-stage production build (non-root, health check)
docker-compose.yml                    # Local dev: SQLite (default) or Postgres (--profile postgres)
Makefile                              # Developer shortcuts: make install-dev, make test, make run
.vscode/
├── settings.json                 # Formatter (Ruff), test runner (pytest), editor rulers
├── extensions.json               # Recommended extensions (Ruff, Pylance, Copilot, REST Client)
├── launch.json                   # Debug: FastAPI dev server + pytest configs
└── mcp.json                      # MCP server templates (SQLite, GitHub, Postgres — all commented out)
.github/
├── copilot-instructions.md       # Global rules — loaded on every Copilot interaction
├── instructions/                 # File-scoped coding standards (auto-loaded via applyTo)
│   ├── python.instructions.md
│   ├── docstring.instructions.md
│   ├── fastapi.instructions.md
│   ├── tests.instructions.md
│   └── doc.instructions.md
├── prompts/                      # Reusable prompt templates (Ctrl+Shift+P → Chat: Use Prompt)
│   ├── analyze-jira-ticket.prompt.md
│   ├── fix-precommit.prompt.md
│   ├── generate-tests.prompt.md
│   ├── prepare-pr.prompt.md
│   └── workflow.prompt.md
├── agents/                       # Custom AI personas (@agent-name in Chat)
│   ├── planner.agent.md
│   └── fastapi-implementer.agent.md
└── skills/                       # On-demand multi-step workflows (/skill-name in Chat)
    └── review-domain-implementation/
        ├── SKILL.md
        └── references/
            └── review-checklist.md
src/
├── main.py                       # FastAPI app entry point + /health endpoint
├── config.py                     # BaseSettings — reads from .env
├── schemas.py                    # CustomModel base + HealthResponse
├── exceptions.py                 # AppError(HTTPException) base
├── database.py                   # Async SQLAlchemy engine + get_db dependency
├── api/v1/router.py              # v1 version router — aggregates domain routers
└── todos/                        # ← Reference domain: replace with your own
    ├── models.py, schemas.py, exceptions.py
    ├── repository.py, service.py, router.py
tests/
├── conftest.py                   # Isolated async SQLite fixtures (db_session, client)
└── todos/
    └── test_router.py            # Reference tests for the Todos domain
```

---

## Adapting to Your Project

This template is designed to be ported. Everything generic stays; only domain-specific names change.

### Step 1 — Rename the project

```toml
# pyproject.toml
[project]
name = "your-project-name"          # ← change from "todos"
```

### Step 2 — Replace the Todos domain

The `todos` domain is a **reference implementation** showing the full pattern. Delete it and create your own:

```bash
# Remove the reference domain
rm -rf src/todos tests/todos

# Create your first domain (e.g., "invoices")
mkdir -p src/invoices tests/invoices
touch src/invoices/{__init__,models,schemas,exceptions,repository,service,router}.py
touch tests/invoices/{__init__,test_router}.py
```

Register it in `src/api/v1/router.py`:
```python
from src.invoices.router import router as invoices_router
v1_router.include_router(invoices_router)
```

### Step 3 — Update the Copilot instructions

In `.github/copilot-instructions.md`, the **Project Goals** section describes a FastAPI backend — update it with your domain and business context. The architecture rules, testing rules, and code quality rules are generic and stay as-is.

In `.github/instructions/fastapi.instructions.md`, update any domain-specific examples (field names, endpoint paths) to match your domain model.

### Step 4 — Choose your CI/CD platform

This template ships **no CI pipeline file** — wire your platform to:

```bash
make lint   # ruff + mypy + file hygiene
make test   # pytest with coverage (outputs coverage.xml)
```

| Platform | File to create |
|----------|---------------|
| GitHub Actions | `.github/workflows/ci.yml` |
| GitLab CI | `.gitlab-ci.yml` |
| Azure DevOps | `azure-pipelines.yml` |
| Jenkins | `Jenkinsfile` |

All platforms run the same 3-step sequence:
1. `pip install -r requirements.txt -r dev-requirements.txt && pip install -e .`
2. `make lint`
3. `make test`

### Step 5 — Switch the production database

The default is SQLite (zero config). For production, set `DATABASE_URL` in `.env` or your deployment environment:

```bash
# PostgreSQL
DATABASE_URL=postgresql+asyncpg://user:password@host:5432/dbname

# MySQL
DATABASE_URL=mysql+aiomysql://user:password@host:3306/dbname
```

Add the driver to `requirements.txt`:
```
asyncpg>=0.30    # for PostgreSQL
# aiomysql>=0.2  # for MySQL
```

### What carries over unchanged

| File / directory | Reuse | Action needed |
|------------------|-------|---------------|
| All `.github/instructions/` files | ✅ All | None — generic rules |
| `.github/prompts/` | ✅ All | None — platform-agnostic workflows |
| `.github/agents/` | ✅ All | None — roles don't change |
| `.github/skills/review-domain-implementation/` | ✅ | None — checklist is generic |
| `.copilotignore` | ✅ | None |
| `Dockerfile`, `docker-compose.yml` | ✅ | Update port/service names if needed |
| `Makefile` | ✅ | None |
| `.vscode/` | ✅ | None |
| `pyproject.toml` (tools section) | ✅ | Rename `[project] name` only |
| `.pre-commit-config.yaml` | ✅ | None |
| `src/main.py`, `src/config.py`, `src/schemas.py` | ✅ | None |
| `src/database.py`, `src/exceptions.py` | ✅ | None |
| `src/api/v1/router.py` | ✅ | Swap domain router imports |
| `src/todos/`, `tests/todos/` | ❌ Replace | With your own domains |

---

## Copilot Features at a Glance

| Feature | File Location | How to Activate | Best For |
|---------|--------------|-----------------|----------|
| **Inline Completions + NES** | Built-in | Just type — `Tab` to accept | Boilerplate, repetitive patterns, refactor propagation |
| **Inline Chat** | Built-in | `Ctrl+I` in the editor | Quick in-place edits, `/fix`, `/explain` without switching panels |
| **Copilot Chat** | Built-in | `Ctrl+Shift+I` or sidebar | Explanations, one-off generation, debugging |
| **Copilot Edits (Agent mode)** | Built-in | Agent mode in Chat pane | Multi-file coordinated changes |
| **Copilot cloud agent** | GitHub.com / IDE | Assign a GitHub issue to Copilot | Autonomous feature implementation; produces a PR |
| **Copilot code review** | GitHub.com | Request review on a PR | Automated PR review with fixable suggestions |
| **Copilot CLI** | Terminal | `gh copilot suggest` / `explain` | Agentic terminal sessions, BYOK |
| **Model Selection + BYOK** | Built-in / `~/.copilot/` | Model dropdown in Chat header | Switch Claude/GPT-5/Gemini per task |
| **Custom Instructions** | `.github/instructions/` | Auto-loaded when editing matching files | Team-wide coding standards |
| **Prompt Files** | `.github/prompts/` | `Ctrl+Shift+P` → **Chat: Use Prompt** | Repeatable workflows |
| **Skills** | `.github/skills/` | Auto-detected or `/skill-name` | Workflows that bundle scripts or reference docs |
| **Custom Agents** | `.github/agents/` | `@agent-name` in Chat | Role-specific AI personas |
| **`.copilotignore`** | `.copilotignore` | Automatic | Exclude secrets, venvs, binaries from context |
| **MCP Servers** | `.vscode/mcp.json` | Automatic in agent mode | Connect Copilot to live databases, APIs |

> **Deep-dive:** [COPILOT-FEATURES-GUIDE.md](COPILOT-FEATURES-GUIDE.md) — decision flowchart, comparison matrix, when to use what.

---

## Prompts

| Prompt | Purpose |
|--------|---------|
| `analyze-jira-ticket` | Break a ticket into a structured implementation plan |
| `generate-tests` | Write pytest tests for happy and unhappy paths |
| `fix-precommit` | Fix all lint, format, and type errors reported by pre-commit |
| `prepare-pr` | Generate a structured PR description |
| `workflow` | Orchestrate the full ticket → plan → implement → test → PR cycle |

Invoke: `Ctrl+Shift+P` → **Chat: Use Prompt** → select from the list.

---

## Agents

| Agent | Role | Edits Files? |
|-------|------|-------------|
| `@planner` | Analyzes requirements, produces implementation plan, identifies risks | No |
| `@fastapi-implementer` | Implements code, writes tests, runs pytest + pre-commit | Yes |

---

## Development Workflow

```
Ticket
    → @planner                      — analyze, plan (no file edits)
    → @fastapi-implementer          — implement, test, lint
    → prepare-pr prompt             — generate PR description
    → git push + open PR
```

### Commit convention
```
TODO-<ticket-id>: <short description>
```

### Branch convention
```
TODO-<ticket-id>-<short-slug>
```

---

## Getting Started

1. **Use this as a template** — click *Use this template* on GitHub, or clone and re-init git:
   ```bash
   git clone <this-repo> my-project && cd my-project && rm -rf .git && git init
   ```

2. Install [GitHub Copilot](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot) and [GitHub Copilot Chat](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat) extensions. Sign in.

3. Install dependencies:
   ```bash
   make install-dev
   ```

4. Copy the environment template:
   ```bash
   cp .env.example .env
   ```

5. Follow the [Adapting to Your Project](#adapting-to-your-project) steps above.

6. Open the Chat pane and try `@planner` with your first ticket.

### Running locally

```bash
make run          # uvicorn with --reload on :8000
make test         # pytest with coverage
make lint         # pre-commit run --all-files
```

### Docker

```bash
make docker-up    # API + SQLite (default, no extra services)
make docker-pg    # API + PostgreSQL (--profile postgres)
make docker-down  # stop and clean up
```

---

## Resources

- [GitHub Copilot Documentation](https://docs.github.com/en/copilot)
- [VS Code Copilot Customization Guide](https://code.visualstudio.com/docs/copilot/copilot-customization)
- [Ruff Rules Reference](https://docs.astral.sh/ruff/rules/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Full Copilot Feature Guide →](COPILOT-FEATURES-GUIDE.md)
