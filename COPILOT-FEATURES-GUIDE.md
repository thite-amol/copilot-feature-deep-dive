# GitHub Copilot Features — Workflow Guide

> When to use what, how they connect, and honest pros/cons for each feature in this repository.

← [Back to README](README.md) for repo structure, getting started, and quick-activation reference.

---

## Contents

1. [Inline Completions](#1-inline-completions)
2. [Copilot Chat](#2-copilot-chat-sidebar)
3. [Copilot Edits](#3-copilot-edits-multi-file-agent-mode)
4. [Custom Instructions](#4-custom-instructions-instructionsmd)
5. [Prompt Files](#5-prompt-files-promptmd)
6. [Skills](#6-skills-skillmd--bundled-assets)
7. [Custom Agents](#7-custom-agents-agentmd)
8. [Decision Flowchart — What to Use When](#decision-flowchart--what-to-use-when)
9. [Feature Comparison Matrix](#feature-comparison-matrix)
10. [Workflow Combinations](#workflow-combinations-that-work-well)
11. [Anti-Patterns](#anti-patterns--what-not-to-do)
12. [Quick Reference Card](#quick-reference-card)

---

## Feature Map — The Big Picture

```
┌─────────────────────────────────────────────────────────────────────┐
│                     GITHUB COPILOT ECOSYSTEM                        │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  CORE FEATURES (built-in)                                           │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐ │
│  │ Inline           │  │ Copilot Chat     │  │ Copilot Edits    │ │
│  │ Completions      │  │ (Sidebar)        │  │ (Multi-file)     │ │
│  │                  │  │                  │  │                  │ │
│  │ Ghost text as    │  │ Conversational   │  │ Apply changes    │ │
│  │ you type         │  │ Q&A + commands   │  │ across files     │ │
│  └──────────────────┘  └──────────────────┘  └──────────────────┘ │
│                                                                     │
│  CUSTOMIZATION LAYER (team-configured, committed to git)            │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐ │
│  │ Instructions     │  │ Prompt Files     │  │ Custom Agents    │ │
│  │ (.instructions   │  │ (.prompt.md)     │  │ (.agent.md)      │ │
│  │  .md)            │  │                  │  │                  │ │
│  │ Rules Copilot    │  │ Reusable prompt  │  │ Specialized AI   │ │
│  │ always follows   │  │ templates        │  │ personas         │ │
│  └──────────────────┘  └──────────────────┘  └──────────────────┘ │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │ Skills (SKILL.md + bundled assets)                           │  │
│  │ On-demand multi-step workflows; load only when relevant      │  │
│  │ Can bundle scripts, reference docs, and templates            │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                     │
│  INTEGRATION LAYER (ecosystem participants)                         │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐ │
│  │ @workspace       │  │ @github          │  │ @vscode          │ │
│  │ Searches all     │  │ GitHub PRs,      │  │ Editor settings, │ │
│  │ project files    │  │ issues, reviews  │  │ extensions       │ │
│  └──────────────────┘  └──────────────────┘  └──────────────────┘ │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 1. Inline Completions

### What It Is
Ghost text suggestions that appear as you type. Copilot predicts the next lines based on your current file, open tabs, and project context.

### When to Use

| Use For | Don't Use For |
|---------|---------------|
| Writing new functions/classes | Complex multi-file refactoring |
| Repetitive patterns (CRUD, tests) | Understanding existing code |
| Boilerplate (imports, config) | Architectural decisions |
| Filling in obvious implementations | Debugging logic errors |

### How to Get Better Suggestions

1. **Name files clearly** — `models.py` gets model suggestions, `test_router.py` gets test suggestions
2. **Write a comment first** — `# fetch all items filtered by status` guides the completion toward the exact shape you want
3. **Keep relevant files open** — Copilot reads your open tabs for context
4. **Start typing the signature** — the more context you provide upfront, the better the suggestion

### Pros & Cons

| Pros | Cons |
|------|------|
| Zero friction — just type | Can suggest outdated patterns |
| Reads file context automatically | No conversation — take it or leave it |
| Very fast (sub-second) | Sometimes suggests wrong library/API |
| Great for boilerplate | Can't ask "why" or request changes |
| Requires no setup | Suggestions may not follow team standards without instructions |

### Key Shortcuts

| Shortcut | Action |
|----------|--------|
| `Tab` | Accept full suggestion |
| `Ctrl + →` | Accept word by word |
| `Alt + ]` | Next alternative |
| `Alt + [` | Previous alternative |
| `Ctrl + Enter` | Show all alternatives in panel |
| `Esc` | Dismiss |

---

## 2. Copilot Chat (Sidebar)

### What It Is
A conversational AI assistant panel in VS Code. You can ask questions, reference files, and get explanations or code generation.

### When to Use

| Use For | Don't Use For |
|---------|---------------|
| Understanding unfamiliar code | Simple line completions (use inline) |
| Generating a whole new file | Repeating the same prompt often (use prompt files) |
| Debugging errors | Multi-file orchestrated changes (use agents) |
| Learning patterns and APIs | Production deployment decisions |
| One-off code generation | Security-critical code without review |

### Built-in Commands

| Command | What It Does | Best For |
|---------|--------------|----------|
| `/explain` | Explains selected code | Understanding legacy code |
| `/fix` | Fixes errors in selection | Quick bug fixes |
| `/tests` | Generates test cases | Coverage after implementation |
| `/doc` | Adds documentation | Docstrings and comments |
| `/clear` | Clears chat history | Starting fresh context |

### Context References

| Reference | What It Adds | Example |
|-----------|--------------|---------|
| `#file:path` | Entire file content | `#file:.github/instructions/python.instructions.md` |
| `#selection` | Currently selected code | Highlight + reference |
| `@workspace` | Searches all project files | "Where is the router registered?" |
| `#codebase` | Broader codebase search | Architecture questions |

### Pros & Cons

| Pros | Cons |
|------|------|
| Conversational — can iterate | Context window is limited |
| Reads referenced files precisely | Can "forget" earlier context in long chats |
| Commands are quick and memorable | Generic if you don't give context |
| Can explain AND generate | No file editing in basic mode |
| Great for learning | Slower than inline for simple completions |

---

## 3. Copilot Edits (Multi-file Agent Mode)

### What It Is
An agent that can read, create, and modify multiple files in your workspace. It plans changes and applies them with your approval.

### When to Use

| Use For | Don't Use For |
|---------|---------------|
| Implementing a feature across multiple files | Single-line fixes (use inline or /fix) |
| Creating connected components (model + schema + router) | Understanding code (use Chat) |
| Refactoring with file moves | Exploratory questions |
| Adding tests for existing code | Simple explanations |
| Applying a pattern across many files | |

### Pros & Cons

| Pros | Cons |
|------|------|
| Handles multi-file changes atomically | Can be slow for large changes |
| Shows diff before applying | Sometimes creates unnecessary files |
| Understands project structure | May not follow conventions without instructions |
| Can run terminal commands | Needs careful review for large diffs |
| Iterative — fixes its own mistakes | Token-heavy for complex tasks |

---

## 4. Custom Instructions (`.instructions.md`)

### What It Is
Markdown files that define rules Copilot must follow. They load automatically based on `applyTo` glob patterns.

### Teaching Example — How Instructions Work in This Repository

This repository uses a FastAPI + SQLite Todo CRUD app as a **worked example** inside the instruction files. You can see how domain-specific rules (field names, validation rules, layer responsibilities) are expressed in `.github/copilot-instructions.md` and `.github/instructions/fastapi.instructions.md`. The app itself is not implemented — the purpose is to show what well-written, concrete instructions look like so you can copy the pattern for your own domain.

**Adapting to your domain:** Replace the Todo-specific field and path rules with your own domain model, then update `applyTo` globs to match your folder structure. The five `*.instructions.md` files (python, fastapi, docstring, tests, doc) are generic enough to reuse with minimal edits.

### When to Use

| Use For | Don't Use For |
|---------|---------------|
| Enforcing coding standards | One-off generation tasks |
| Defining architecture rules | Personal preferences (use user settings) |
| Team-wide conventions | Dynamic/changing requirements |
| Language/framework patterns | Business logic rules |
| Docstring/comment style | Temporary experiments |

### File Types

| File | Location | Scope |
|------|----------|-------|
| `copilot-instructions.md` | `.github/` | Global — every interaction |
| `*.instructions.md` | `.github/instructions/` | File-pattern scoped via `applyTo` |

### How `applyTo` Works

```yaml
---
applyTo: "**/*.py"          # All Python files
---

---
applyTo: "tests/**/*.py"   # Only test files
---

---
applyTo: "**/{router,schemas,service}.py"  # Specific file names
---
```

### Pros & Cons

| Pros | Cons |
|------|------|
| Version-controlled (git) | Team needs to maintain them |
| Automatic — no action needed per prompt | Can conflict if poorly organized |
| Shared across team | No runtime validation (Copilot may still deviate) |
| Works in all modes (inline, chat, agents) | Adds tokens to every request (cost) |
| Reduces code review friction | Learning curve for writing good instructions |

### Best Practices

1. Keep instructions concise — bullet points, not essays
2. One concern per file (Python style, FastAPI rules, test patterns)
3. Use concrete examples, not abstract rules
4. Update when conventions change
5. Don't duplicate what's in `pyproject.toml` or linter configs

---

## 5. Prompt Files (`.prompt.md`)

### What It Is
Reusable prompt templates stored in the repository. Invoked via Command Palette. Can include `{{input}}` placeholders and specify execution mode.

### When to Use

| Use For | Don't Use For |
|---------|---------------|
| Repeated workflows (analyze ticket, generate tests) | One-off questions (use Chat) |
| Team-standardized processes | Simple code generation |
| Complex multi-step prompts | Personal scratch prompts |
| Onboarding new developers | Static documentation |
| Enforcing output format | |

### Anatomy of a Prompt File

```yaml
---
name: my-prompt              # How it appears in Command Palette
description: What it does    # Shown as subtitle
mode: agent                  # Optional: 'agent' enables file-editing mode; omit for read-only
---

Your prompt text here.

Can reference:
- Files: #file:path/to/file.py
- Variables: {{input}} — user fills this in at invocation time

Supports full markdown formatting.
```

### Prompts in This Project

| Prompt | Mode | Purpose | Input |
|--------|------|---------|-------|
| `analyze-jira-ticket` | Chat | Break a ticket into a structured implementation plan | Ticket content |
| `generate-tests` | Agent | Write pytest tests for happy and unhappy paths | Function/module reference |
| `fix-precommit` | Agent | Fix all lint/format/type errors reported by pre-commit | Error output |
| `prepare-pr` | Chat | Generate a structured PR description with checklist, risk, and rollback plan | (reads git diff) |
| `workflow` | Agent | Orchestrate the full ticket → plan → implement → test → PR cycle | Ticket content |

> **Note:** The `implement-todo-ticket` prompt referenced in some older docs no longer exists in this repository. Use `workflow` for end-to-end implementation.

> **Adapting `generate-tests` to your domain:** The `generate-tests` prompt currently references Todo-specific test patterns (HTTP status codes, AAA structure). When you apply it to a different domain, update the prompt file's description and examples to match your own entities and endpoints.

### Pros & Cons

| Pros | Cons |
|------|------|
| Reusable across team | Need to remember to use them |
| Version-controlled | Can become stale if not maintained |
| Standardizes output quality | `{{input}}` is the only variable (limited templating) |
| Reduces prompt engineering per developer | Must be in `.github/prompts/` directory |
| Self-documenting workflow | Can't chain prompts automatically |

---

## 6. Skills (`SKILL.md` + bundled assets)

### What It Is
Skills are directories under `.github/skills/` that contain a `SKILL.md` procedure file plus optional bundled assets (scripts, reference docs, templates). Copilot loads them **only when relevant** — either auto-detected from your request or invoked explicitly with a slash command.

### Key Difference from Prompt Files

| | Prompt File | Skill |
|-|-------------|-------|
| Bundles scripts/docs? | No | **Yes** |
| Triggered automatically? | No (manual invoke) | **Yes** (auto-detected) |
| Source | Project only | **Project + Extensions + Built-in** |
| Use when | Pure text workflow | Workflow needs assets or auto-detection |

### When to Use

| Use For | Don't Use For |
|---------|---------------|
| Workflows that need bundled scripts or reference docs | Simple prompt-only workflows (use prompt file) |
| Auto-detecting the right tool for a request | Workflows you always invoke manually |
| Extending Copilot via third-party extensions | One-off tasks |
| Structured code/PR reviews with checklists | Simple Q&A |

### Directory Layout

```
.github/skills/<skill-name>/
├── SKILL.md                # Required: YAML front matter + step-by-step procedure
├── scripts/                # Optional: executable helpers (bash, Python, etc.)
├── references/             # Optional: domain docs loaded on demand by the procedure
└── assets/                 # Optional: templates and boilerplate
```

### Real Example — `review-todo-implementation`

The skill in this repository bundles a separate `references/review-checklist.md` alongside its `SKILL.md`. The checklist is loaded on demand by the procedure — not on every request.

```
.github/skills/review-todo-implementation/
├── SKILL.md                        # Procedure: scope → inspect files → report findings
└── references/
    └── review-checklist.md         # Loaded on demand when the procedure references it
```

Invoke it explicitly with `/review-todo-implementation` in Chat, or just say:
> "Is this PR-ready?" / "Review my router implementation" / "Check this against project standards"
— Copilot auto-detects the match and loads the skill.

### Progressive Loading — Why Skills Are Efficient

| Stage | What Loads | Token Cost |
|-------|-----------|------------|
| Discovery | Only `name` + `description` from front matter | ~100 tokens |
| Instruction | Full `SKILL.md` body when description matches | < 5 000 tokens |
| Resources | Scripts and reference files only when referenced in procedure | On-demand |

Most requests skip skills entirely. When a match is found, only what is needed is loaded.

### Skills from Extensions and Built-ins

You get Skills from three sources without writing anything:

| Skill | Source | Triggered When |
|-------|--------|---------------|
| `troubleshoot` | Built-in Copilot | "Why did Copilot ignore my instructions?" |
| `agent-customization` | Built-in Copilot | "Create/fix my `.instructions.md` or `.agent.md`" |
| `create-pull-request` | GitHub Pull Requests extension | "Open a PR from this branch" |
| `address-pr-comments` | GitHub Pull Requests extension | "Fix the review comments on this PR" |

### Anatomy of a Skill File

```yaml
---
name: your-skill-name
description: |
  What it does and when to use it. Max 1 024 characters.
  USE FOR: [specific trigger phrases].
  DO NOT USE FOR: [anti-patterns].
user-invocable: true          # Enables /your-skill-name slash command
argument-hint: "Optional hint shown when user types /your-skill-name"
---

## Procedure

### Step 1 — Do X
Instructions here. Can reference bundled files:
[Run the helper script](./scripts/run.sh)
[Load the checklist](./references/checklist.md)

### Step 2 — Do Y
...
```

### Pros & Cons

| Pros | Cons |
|------|------|
| Bundles assets — scripts and docs travel with the workflow | More files to maintain than a prompt |
| Auto-detected — no need to remember to invoke | Harder to debug when Copilot doesn't detect the match |
| Progressive loading — unused skills cost almost nothing | Skills from extensions depend on that extension being installed |
| Three sources — project + extensions + built-in Copilot | Cannot chain skills automatically |
| Slash command support | SKILL.md description must be precise to trigger correctly |

---

## 7. Custom Agents (`.agent.md`)

### What It Is
Specialized Copilot personas with defined roles, behaviors, and constraints. Invoked with `@agent-name` in Chat.

### When to Use

| Use For | Don't Use For |
|---------|---------------|
| Role-specific tasks (planning vs coding) | Simple questions (use Chat) |
| Enforcing constraints (read-only vs read-write) | One-time ad-hoc tasks |
| Complex multi-step implementations | Tasks outside Copilot's capability |
| Consistent behavior across team members | Quick inline suggestions |
| Separation of concerns | |

### Anatomy of an Agent File

```yaml
---
name: my-agent
description: One-line purpose description.
---

You are a [role description].

Your job is to [primary task].

Rules:
- Rule 1
- Rule 2
- ...

After completing, always [post-step].
```

### Agents in This Project

| Agent | Role | Edits Files? | Key Behaviors |
|-------|------|--------------|---------------|
| `@planner` | Technical Lead | No | Analyzes, plans, identifies risks |
| `@fastapi-implementer` | Senior Engineer | Yes | Codes, tests, lints, suggests PR |

### Pros & Cons

| Pros | Cons |
|------|------|
| Clear role separation | Limited to what Copilot can do |
| Constraints prevent accidents (planner can't edit) | No inter-agent communication |
| Consistent behavior per invocation | Can still deviate from rules on complex tasks |
| Team members invoke right agent for right task | Need to switch agents manually |
| Self-documenting team workflow | Agent definitions affect token budget |

---

## Decision Flowchart — What to Use When

```
START: What do I need?
│
├── "I'm typing code and want suggestions"
│   └── → INLINE COMPLETIONS (just type, Tab to accept)
│
├── "I need to understand or ask about code"
│   └── → COPILOT CHAT (/explain, @workspace, #file)
│
├── "I need to fix an error"
│   ├── Simple error in one file → /fix or inline
│   └── Complex error across files → Chat with context references
│
├── "I need to generate a new file or feature"
│   ├── Single file → Chat (describe what you need)
│   └── Multiple connected files → Agent mode (Copilot Edits or @fastapi-implementer)
│
├── "I want Copilot to follow our team's rules automatically"
│   └── → CUSTOM INSTRUCTIONS (.instructions.md with applyTo)
│
├── "I'm doing a task I'll repeat — no bundled assets needed"
│   └── → PROMPT FILE (.prompt.md, Ctrl+Shift+P → Chat: Use Prompt)
│
├── "I need a repeatable workflow that bundles scripts or reference docs"
│   └── → SKILL (SKILL.md + assets, auto-detected or /skill-name)
│
├── "I need a specific AI role (plan vs implement)"
│   └── → CUSTOM AGENT (.agent.md, invoke with @name)
│
├── "I need to review code against project standards before a PR"
│   └── → SKILL: /review-todo-implementation
│       (or ask "Is this implementation PR-ready?" — Copilot auto-detects)
│
└── "I want the full pipeline: ticket → PR"
    └── → WORKFLOW PROMPT + AGENTS
        1. @planner          (analyze — no file edits)
        2. @fastapi-implementer  (implement, test, lint)
        3. fix-precommit     (clean up any remaining issues)
        4. prepare-pr        (generate PR description)
```

---

## Feature Comparison Matrix

| Dimension | Inline | Chat | Edits/Agent | Instructions | Prompts | Skills | Agents |
|-----------|--------|------|-------------|--------------|---------|--------|--------|
| Speed | Instant | Fast | Medium | N/A (passive) | Fast | Medium | Medium |
| Scope | Current line/block | One conversation | Multi-file | All interactions | Per invocation | Per invocation | Per invocation |
| Edits files? | Yes (inline) | No (shows code) | Yes | N/A | Depends on `mode` | No (procedure only) | Depends on rules |
| Context awareness | Open tabs + file | Explicit references | Full workspace | Auto-loaded | Explicit | Auto-detected | Full workspace |
| Bundles assets? | No | No | No | No | No | **Yes** | No |
| Auto-triggered? | Yes (as you type) | No | No | **Yes** | No | **Yes** | No |
| Team-shareable? | No | No | No | Yes (git) | Yes (git) | Yes (git) | Yes (git) |
| Sources | Built-in | Built-in | Built-in | Project/User | Project/User | **Project/Extensions/Built-in** | Project/User |
| Requires setup? | None | None | None | Write .md files | Write .md files | Write SKILL.md | Write .md files |
| Learning curve | None | Low | Low | Medium | Low | Medium | Medium |
| Best for | Typing speed | Understanding | Building | Standards | Repeated tasks | Bundled workflows | Role separation |

---

## Workflow Combinations That Work Well

### Combo 1: Instructions + Inline
> Set up `.instructions.md` files → then just type code → inline suggestions follow your rules automatically.

**Result:** Fast coding that already matches team standards.

---

### Combo 2: Prompt + Agent
> Use `analyze-jira-ticket` prompt to plan → feed plan to `@fastapi-implementer` agent.

**Result:** Structured planning followed by disciplined execution.

---

### Combo 3: Chat + /fix + fix-precommit prompt
> Write code → Chat explains errors → `/fix` for quick ones → `fix-precommit` for batch fixing.

**Result:** Never get stuck on lint/type errors again.

---

### Combo 4: Instructions + Agent + Prompt (Full Pipeline)
> Instructions set the rules → Agent follows them during implementation → Prompt standardizes PR output.

**Result:** Consistent, reviewable, team-aligned output every time.

---

## Anti-Patterns — What NOT to Do

| Anti-Pattern | Why It Fails | Better Approach |
|--------------|--------------|-----------------|
| Blindly accepting all inline suggestions | May introduce bugs or wrong patterns | Review each suggestion, use `Alt+]` for alternatives |
| Writing a 500-line instructions file | Token bloat, Copilot may ignore parts | Split into focused files with `applyTo` |
| Using Chat for repetitive prompts | Wastes time re-typing | Create a `.prompt.md` file |
| Using one agent for everything | No guardrails, unpredictable behavior | Separate planning from implementation |
| Never updating instruction files | Copilot learns stale patterns | Review instructions quarterly |
| Skipping review of agent output | Agents can generate plausible but wrong code | Always run tests + linting |
| Over-specifying in instructions | Copilot becomes rigid and verbose | Rules should be guardrails, not scripts |

---

## Quick Reference Card

```
┌──────────────────────────────────────────────────────────┐
│  COPILOT QUICK REFERENCE                                 │
├──────────────────────────────────────────────────────────┤
│                                                          │
│  KEYBOARD SHORTCUTS                                      │
│  Tab           → Accept inline suggestion                │
│  Esc           → Dismiss suggestion                      │
│  Alt+]         → Next suggestion                         │
│  Ctrl+Enter    → See all alternatives                    │
│  Ctrl+I        → Open inline chat                        │
│  Ctrl+Shift+I  → Open Copilot Chat panel                 │
│                                                          │
│  SLASH COMMANDS (in Chat)                                │
│  /explain      → Explain selected code                   │
│  /fix          → Fix selected error                      │
│  /tests        → Generate tests                          │
│  /doc          → Generate documentation                  │
│  /review-todo-implementation → Run review skill          │
│                                                          │
│  PARTICIPANTS (in Chat)                                  │
│  @workspace    → Search whole project                    │
│  @github       → GitHub PRs, issues, reviews             │
│  @vscode       → VS Code settings and extensions         │
│  @planner      → Planning agent (no file edits)          │
│  @fastapi-implementer → Implementation agent             │
│                                                          │
│  CONTEXT REFERENCES (in Chat)                            │
│  #file:path    → Inject a specific file                  │
│  #selection    → Reference currently selected code       │
│  #codebase     → Broad semantic search of workspace      │
│                                                          │
│  PROMPTS                                                 │
│  Ctrl+Shift+P → "Chat: Use Prompt"                       │
│                → analyze-jira-ticket                     │
│                → generate-tests                          │
│                → fix-precommit                           │
│                → prepare-pr                              │
│                → workflow                                │
│                                                          │
└──────────────────────────────────────────────────────────┘
```
