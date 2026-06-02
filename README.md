# GitHub Copilot Feature Guide

> A hands-on reference repository for the full GitHub Copilot customization stack — instruction files, prompt templates, skills, and custom agents — ready to study, adapt, and use in your own projects.

---

## How to Use This Repository

| Document | Purpose |
|----------|---------|
| **README** (this file) | Repo overview, structure, getting started |
| [COPILOT-FEATURES-GUIDE.md](COPILOT-FEATURES-GUIDE.md) | Deep-dive reference: when to use each feature, pros/cons, decision flowchart, comparison matrix, quick-reference card |

---

## Repository Structure

```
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
    └── review-todo-implementation/
        ├── SKILL.md
        └── references/
            └── review-checklist.md
```

---

## Features at a Glance

| Feature | File Location | How to Activate | Best For |
|---------|--------------|-----------------|----------|
| **Inline Completions** | Built-in | Just type — `Tab` to accept | Boilerplate, repetitive patterns |
| **Copilot Chat** | Built-in | `Ctrl+Shift+I` or sidebar | Explanations, one-off generation, debugging |
| **Copilot Edits** | Built-in | Agent mode in Chat pane | Multi-file coordinated changes |
| **Custom Instructions** | `.github/instructions/` | Auto-loaded when editing matching files | Team-wide coding standards |
| **Prompt Files** | `.github/prompts/` | `Ctrl+Shift+P` → **Chat: Use Prompt** | Repeatable workflows (analyze ticket, generate tests, PR) |
| **Skills** | `.github/skills/` | Auto-detected or `/skill-name` in Chat | Workflows that bundle scripts or reference docs |
| **Custom Agents** | `.github/agents/` | `@agent-name` in Chat | Role-specific AI personas (planner, implementer) |

> **Need help choosing?** See the [decision flowchart](COPILOT-FEATURES-GUIDE.md#decision-flowchart--what-to-use-when) and [feature comparison matrix](COPILOT-FEATURES-GUIDE.md#feature-comparison-matrix) in the guide.

---

## Prompts in This Repository

| Prompt | Purpose |
|--------|---------|
| `analyze-jira-ticket` | Break a ticket into a structured implementation plan |
| `generate-tests` | Write pytest tests for happy and unhappy paths |
| `fix-precommit` | Fix all lint, format, and type errors reported by pre-commit |
| `prepare-pr` | Generate a structured PR description |
| `workflow` | Orchestrate the full ticket → plan → implement → test → PR cycle |

Invoke any prompt: `Ctrl+Shift+P` → **Chat: Use Prompt** → select from the list.

---

## Agents in This Repository

| Agent | Role | Edits Files? |
|-------|------|-------------|
| `@planner` | Analyzes requirements, produces implementation plan, identifies risks | No |
| `@fastapi-implementer` | Implements code, writes tests, runs pytest + pre-commit | Yes |

---

## Skills in This Repository

| Skill | Triggered When |
|-------|---------------|
| `review-todo-implementation` | "Is this PR-ready?", "Review my endpoint", `/review-todo-implementation` |

---

## Full Development Workflow

```
Jira ticket
    → @planner                  — analyze, plan (no file edits)
    → @fastapi-implementer      — implement, test, lint
    → prepare-pr prompt         — generate PR description
    → git push + open PR
```

### Commit Convention
```
TODO-<ticket-id>: <short description>
```

### Branch Convention
```
TODO-<ticket-id>-<short-slug>
```

---

## Getting Started

1. Clone this repository and open it in VS Code.
2. Install [GitHub Copilot](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot) and [GitHub Copilot Chat](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat).
3. Sign in to GitHub Copilot.
4. Run `pre-commit install` to enable the pre-commit hooks.
5. Read `.github/copilot-instructions.md` to understand the global rules Copilot follows.
6. Browse `.github/instructions/` for the file-scoped coding standards.
7. Open the Chat pane and try `@planner` with a feature description to see the workflow in action.

---

## Resources

- [GitHub Copilot Documentation](https://docs.github.com/en/copilot)
- [VS Code Copilot Customization Guide](https://code.visualstudio.com/docs/copilot/copilot-customization)
- [Copilot Custom Instructions Reference](https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot)
- [Full Feature Guide →](COPILOT-FEATURES-GUIDE.md)
