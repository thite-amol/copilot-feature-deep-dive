# GitHub Copilot Features — Workflow Guide

> When to use what, how they connect, and honest pros/cons for each feature in this repository.

← [Back to README](README.md) for repo structure, getting started, and quick-activation reference.

---

## Contents

1. [Inline Completions](#1-inline-completions)
2. [Copilot Chat](#2-copilot-chat-sidebar)
3. [Inline Chat (`Ctrl+I`)](#3-inline-chat-ctrli)
4. [Copilot Edits](#4-copilot-edits-multi-file-agent-mode)
5. [Model Selection](#5-model-selection)
6. [Custom Instructions](#6-custom-instructions-instructionsmd)
7. [Prompt Files](#7-prompt-files-promptmd)
8. [Skills](#8-skills-skillmd--bundled-assets)
9. [Custom Agents](#9-custom-agents-agentmd)
10. [`.copilotignore` — Context Filtering](#10-copilotignore--context-filtering)
11. [MCP Servers](#11-mcp-servers-model-context-protocol)
12. [Decision Flowchart — What to Use When](#decision-flowchart--what-to-use-when)
13. [Feature Comparison Matrix](#feature-comparison-matrix)
14. [Workflow Combinations](#workflow-combinations-that-work-well)
15. [Anti-Patterns](#anti-patterns--what-not-to-do)
16. [Quick Reference Card](#quick-reference-card)

---

## Feature Map — The Big Picture

```
┌─────────────────────────────────────────────────────────────────────┐
│                     GITHUB COPILOT ECOSYSTEM                        │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  CORE FEATURES (built-in, VS Code)                                  │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐ │
│  │ Inline           │  │ Copilot Chat     │  │ Copilot Edits    │ │
│  │ Completions      │  │ (Sidebar)        │  │ (Agent mode)     │ │
│  │ + Next Edit      │  │                  │  │                  │ │
│  │ Suggestions      │  │ Conversational   │  │ Multi-file       │ │
│  │ (NES)            │  │ Q&A + commands   │  │ changes + tools  │ │
│  └──────────────────┘  └──────────────────┘  └──────────────────┘ │
│  ┌──────────────────┐  ┌──────────────────┐                       │
│  │ Inline Chat      │  │ Model Selection  │                       │
│  │ (Ctrl+I)         │  │ + BYOK           │                       │
│  │                  │  │                  │                       │
│  │ Targeted in-     │  │ Claude/GPT-5/    │                       │
│  │ editor edits     │  │ Gemini + auto    │                       │
│  └──────────────────┘  └──────────────────┘                       │
│                                                                     │
│  AGENTIC LAYER (autonomous, may run outside VS Code)                │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐ │
│  │ Copilot cloud    │  │ Copilot CLI      │  │ Copilot code     │ │
│  │ agent            │  │ (terminal)       │  │ review           │ │
│  │                  │  │                  │  │                  │ │
│  │ GitHub-hosted;   │  │ Local agentic    │  │ Automated PR     │ │
│  │ issue → PR       │  │ sessions + fleet │  │ review on GitHub │ │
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
│  └──────────────────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │ .copilotignore                                               │  │
│  │ Excludes secrets, venvs, and binaries from Copilot context   │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                     │
│  INTEGRATION LAYER (ecosystem participants)                         │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐ │
│  │ @workspace       │  │ @github          │  │ @vscode          │ │
│  │ Searches all     │  │ GitHub PRs,      │  │ Editor settings, │ │
│  │ project files    │  │ issues, reviews  │  │ extensions       │ │
│  └──────────────────┘  └──────────────────┘  └──────────────────┘ │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │ MCP Servers (Model Context Protocol)                         │  │
│  │ Connect Copilot to databases, APIs, and CI/CD pipelines      │  │
│  │ Configured via mcp.json — hundreds of community servers      │  │
│  └──────────────────────────────────────────────────────────────┘  │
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

### Next Edit Suggestions (NES)

Available in VS Code, Xcode, and Eclipse. Copilot predicts **where your next edit will be** after you make a change, and pre-fills a suggestion at that location. Use `Tab` to jump to and accept it, or `Esc` to dismiss.

```
You rename a parameter → Copilot highlights every downstream usage and
pre-fills the rename. Tab through each one to accept.
```

This is particularly powerful for: refactoring chains, rename propagation, and fixing a pattern across a file.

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
| `#editor` | Full content of the active editor tab | "Explain what this file does" |
| `#sym` | Resolved symbol under the cursor | Hover a function name + reference |
| `#terminalLastCommand` | Output of the last terminal command | Paste error → "why did this fail?" |
| `#terminalSelection` | Selected text in the terminal panel | Highlight a stack trace + reference |
| `#codebase` | Broader semantic workspace search | Architecture questions |
| `@workspace` | Searches all project files | "Where is the router registered?" |

### Pros & Cons

| Pros | Cons |
|------|------|
| Conversational — can iterate | Context window is limited |
| Reads referenced files precisely | Can "forget" earlier context in long chats |
| Commands are quick and memorable | Generic if you don't give context |
| Can explain AND generate | No file editing in basic mode |
| Great for learning | Slower than inline for simple completions |

---

## 3. Inline Chat (`Ctrl+I`)

### What It Is
A floating prompt box that opens directly inside the editor at your cursor position. Unlike the sidebar, Inline Chat applies edits *in place* — you see a diff in the file itself and accept or discard without ever leaving your code.

### When to Use

| Use For | Don't Use For |
|---------|---------------|
| Targeted edits to the block you are looking at | Exploratory Q&A (use Chat sidebar) |
| Generating a function body in place | Multi-file coordinated changes (use Edits) |
| Quick refactors without switching panels | Long multi-turn conversations |
| `/fix`, `/explain`, `/tests` on selected code | Referencing other files with `#file` |

### Key Behaviours

- Opens at cursor with `Ctrl+I`; works on highlighted selection if text is selected
- Slash commands work: `/fix`, `/explain`, `/tests`, `/doc`
- Shows an **inline diff** — accept with `Enter`, discard with `Esc`
- **Stateless** — no conversation history is retained between invocations
- Can target a single line, a selected block, or an entire function

### Pros & Cons

| Pros | Cons |
|------|------|
| Zero context switch — stays in your file | No history — each invocation is fresh |
| Applies diff immediately in-place | Smaller context window than sidebar Chat |
| Slash commands available | Cannot reference other files with `#file` |
| Faster than sidebar for small precise edits | Not suited for multi-turn dialogue |

---

## 4. Copilot Edits (Multi-file Agent Mode)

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

## 5. Model Selection, Plans & BYOK

### What It Is
Copilot supports a large and growing catalog of AI models selectable per conversation. The model picker sits in the Chat panel header — switch at any time. Which models are available depends on your Copilot plan.

**Auto model selection** is the default on all plans: Copilot automatically picks the best model for the task type (completions, chat, agent work). You can override this at any time.

### Plans at a Glance

> Pricing as of mid-2026. Always verify current pricing at [docs.github.com/en/copilot/get-started/plans](https://docs.github.com/en/copilot/get-started/plans).
> Models are updated continuously — see [Supported AI models](https://docs.github.com/en/copilot/reference/ai-models/supported-models) for the current list.

| Plan | Price | Best For | AI Credits/month |
|------|-------|----------|-----------------|
| **Free** | Free | Trying Copilot; 2,000 completions, limited chat | Limited (auto model only) |
| **Student** | Free (verified) | Students; unlimited completions, limited chat | Limited (auto model only) |
| **Pro** | $10/mo | Individuals; unlimited completions + select models | 1,500 |
| **Pro+** | $39/mo | Power users; premium models + priority access | 7,000 |
| **Max** | $100/mo | High-volume users; highest credit allowance | 20,000 |
| **Business** | $19/seat/mo | Teams; policy management + cloud agent | Per-org pool |
| **Enterprise** | $39/seat/mo | Enterprises; all Business features + enterprise controls | Larger org pool |

> **AI Credits** replace the old "requests" model. Every Copilot interaction (chat message, agent task, code review) consumes AI credits. Completions with included models don't consume credits. When you exhaust your monthly allowance, you can pay extra or wait for the next cycle (depending on plan/settings).

### Current Models (mid-2026)

Models are updated frequently. The table below shows the main families; see [Supported AI models](https://docs.github.com/en/copilot/reference/ai-models/supported-models) for the current list.

| Family | Examples | Best For | Min Plan |
|--------|----------|----------|----------|
| **Claude Sonnet** | Sonnet 4.5, 4.6, 5 | Long-context reasoning, following complex instruction files | Pro |
| **Claude Haiku** | Haiku 4.5 | Fast responses, lightweight tasks | Pro |
| **Claude Opus** | Opus 4.5–4.8 | Deep reasoning, hardest problems | Pro+ |
| **GPT-5 family** | GPT-5 mini, GPT-5.4, GPT-5.3-Codex | Coding, balanced quality/speed | Pro |
| **Gemini** | Gemini 2.5 Pro, 3 Flash, 3.1 Pro | Very large context, multi-modal | Pro |
| **MAI / Raptor / Kimi** | MAI-Code-1-Flash, Raptor mini, Kimi-K2.7-Code | Specialised coding tasks | Pro |
| **Auto** | (Copilot chooses) | Everyday tasks — always available | Free |

> **Note:** Premium models (Opus, GPT-5.5, etc.) are available on Pro+ and above. Organisation/enterprise admins can restrict which models members can use.

### When to Switch Models

| Situation | Recommended |
|-----------|-------------|
| Normal coding, chat, quick explanations | Auto (let Copilot decide) |
| Complex multi-file refactor or architecture review | Claude Sonnet 4.6 / 5 |
| Hardest reasoning or debugging | Claude Opus 4.8 |
| Fast iteration with limited credits | Claude Haiku 4.5 or GPT-5 mini |
| Very large codebase context | Gemini 2.5 Pro |

### How to Switch

- **Chat panel**: Click the model name dropdown at the top of the Chat pane and select a model.
- **Per conversation**: Change mid-conversation — the new model applies from the next message onward.
- **Completions**: Change the completion model separately via `Ctrl+Shift+P` → **Copilot: Change Completion Model**.

### BYOK — Bring Your Own Key

BYOK lets you connect external LLM provider API keys (OpenAI, Anthropic, Azure, etc.) to Copilot CLI and the GitHub Copilot app. This bypasses GitHub's model hosting and bills you directly from the provider.

```json
// ~/.copilot/config.json (Copilot CLI example)
{
  "byok": {
    "provider": "anthropic",
    "apiKey": "${env:ANTHROPIC_API_KEY}",
    "model": "claude-opus-4-8"
  }
}
```

**When BYOK is useful:**
- You have enterprise contracts with model providers at better rates
- You need a model not yet in GitHub's catalog
- You want direct billing to your cloud provider (Azure managed identity supported)

> **Security:** Never hard-code API keys. Use `${env:VAR}` references or a secrets manager.

### Pros & Cons

| Pros | Cons |
|------|------|
| Auto selection removes decision fatigue | Premium models require Pro+ or higher |
| Claude excels at following long instruction files | Org admins can restrict model choices |
| Switching is zero-setup — just click the dropdown | AI credits are shared across all Copilot features |
| BYOK unlocks any external model | BYOK is currently CLI/app-only, not IDE Chat |

---

## 6. Custom Instructions (`.instructions.md`)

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

## 7. Prompt Files (`.prompt.md`)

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

## 8. Skills (`SKILL.md` + bundled assets)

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

### Real Example — `review-domain-implementation`

The skill in this repository bundles a separate `references/review-checklist.md` alongside its `SKILL.md`. The checklist is loaded on demand by the procedure — not on every request.

```
.github/skills/review-domain-implementation/
├── SKILL.md                        # Procedure: scope → inspect files → report findings
└── references/
    └── review-checklist.md         # Loaded on demand when the procedure references it
```

Invoke it explicitly with `/review-domain-implementation` in Chat, or just say:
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

## 9. Custom Agents (`.agent.md`)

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

## 10. `.copilotignore` — Context Filtering

### What It Is
A file placed at the repository root that tells Copilot which files and paths to **exclude from its context window**. Uses `.gitignore`-style glob patterns and is applied automatically — no action required per request.

### When to Use

| Use For | Don't Use For |
|---------|---------------|
| Excluding secrets and credentials (`.env`, `*.pem`) | Hiding files from version control (use `.gitignore`) |
| Removing virtual environments and binaries from context | Restricting Copilot's file-editing permissions |
| Reducing token usage for irrelevant large files | Per-user preferences (use VS Code settings) |
| Keeping suggestions focused on your source code | |

### How It Works

Copilot reads `.copilotignore` on every request and strips matching paths before assembling the context window. The file is **not** a security boundary — it is a relevance filter that reduces noise and token consumption.

```
# Pattern syntax (same as .gitignore)

# Exact file
.env

# Wildcard across all directories
**/__pycache__/
*.pyc

# A full directory tree
venv/
.venv/
```

### What's Excluded in This Repository

| Pattern | Reason |
|---------|--------|
| `.env`, `.env.*`, `local.settings.json` | Secrets — must never appear in AI context |
| `env/`, `venv/`, `.venv/`, `ENV/` | Python virtual envs — 700+ irrelevant files |
| `**/__pycache__/`, `*.pyc`, `*.pyo` | Compiled bytecode — noise with no signal |
| `.git/` | Git internals — irrelevant to code generation |
| `**/site-packages/`, `**/*.exe`, `**/*.pem` | Vendored libs and binaries — large and irrelevant |

### Pros & Cons

| Pros | Cons |
|------|------|
| Automatic — zero friction after setup | Not a security control; secrets should also be in `.gitignore` |
| Reduces token cost per request | Must be maintained as project grows |
| Keeps suggestions relevant | No per-directory scoping within a pattern |
| Prevents credentials leaking into context | Copilot may still surface file names in suggestions |
| Version-controlled — shared across team | |

### Best Practices

1. Always exclude `.env` and any file containing credentials or keys
2. Exclude virtual environments (`venv/`, `.venv/`) — they are the biggest source of noise
3. Exclude compiled artefacts (`__pycache__/`, `*.pyc`, `dist/`, `build/`)
4. Optionally comment out CI/CD workflow exclusions if you want Copilot to help with pipeline files
5. Commit `.copilotignore` to git — it is a team configuration, not a personal preference

---

## 11. MCP Servers (Model Context Protocol)

### What It Is
MCP is an open standard that lets Copilot connect to external tools and data sources — databases, APIs, CI/CD systems, file systems, and more. Configured via `mcp.json`, MCP servers appear automatically as callable tools in agent mode.

Without MCP, Copilot can only read the files in your workspace. With MCP, Copilot can query live data and take actions beyond the editor.

### Configuration

MCP servers are declared in `.vscode/mcp.json` (workspace-scoped) or VS Code user `settings.json` (global):

```json
{
  "mcpServers": {
    "postgres": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-postgres", "postgresql://localhost/mydb"]
    },
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": { "GITHUB_TOKEN": "${env:GITHUB_TOKEN}" }
    }
  }
}
```

Once configured, the server's tools are listed in Copilot's tool picker in agent mode — no additional invocation needed.

### Popular MCP Servers

| Server | What It Provides |
|--------|-----------------|
| `@modelcontextprotocol/server-postgres` | Run SQL queries against a Postgres database |
| `@modelcontextprotocol/server-github` | Read PRs, issues, code, and review comments |
| `@modelcontextprotocol/server-sqlite` | Query a local SQLite database |
| `@modelcontextprotocol/server-filesystem` | Read/write files outside the workspace |
| `@azure/mcp` | Azure resource management and queries |

### When to Use

| Use For | Don't Use For |
|---------|---------------|
| Giving Copilot live database schema access | Simple workspace-only tasks |
| Letting Copilot read CI/CD run results | Sensitive production systems without access controls |
| Querying GitHub issues/PRs in context | Sharing configs with real credentials in git |
| Connecting custom internal tooling | |

> **Security:** Never commit `mcp.json` with real credentials. Use environment variable references (`${env:VAR}`). Add any `mcp.json` containing secrets to `.gitignore`.

### Pros & Cons

| Pros | Cons |
|------|------|
| Massive context extension — Copilot can "see" live data | Requires MCP server setup per environment |
| Open standard — hundreds of community servers available | Security surface grows with each connected server |
| Works automatically in agent mode once configured | Server process must be running during Copilot sessions |
| No code changes required — pure configuration | Not all community servers are production-ready |

---

## Decision Flowchart — What to Use When

```
START: What do I need?
│
├── "I'm typing code and want suggestions"
│   └── → INLINE COMPLETIONS (just type, Tab to accept)
│
├── "I want to edit a specific block without leaving my file"
│   └── → INLINE CHAT (Ctrl+I — /fix, /explain, /tests in place)
│
├── "I need to understand or ask about code"
│   └── → COPILOT CHAT (/explain, @workspace, #file, #terminalLastCommand)
│
├── "I need to fix an error"
│   ├── Simple error in one file → /fix or Ctrl+I inline
│   └── Complex error across files → Chat with context references
│
├── "I need to generate a new file or feature"
│   ├── Single file → Chat (describe what you need)
│   └── Multiple connected files → Agent mode (Copilot Edits or @fastapi-implementer)
│
├── "Copilot's answer quality isn't good enough"
│   ├── Switch to Claude Sonnet 4.6/5 for complex refactors
│   ├── Switch to Claude Opus 4.8 for the hardest reasoning
│   ├── Use Auto mode to let Copilot decide per-task
│   └── → MODEL SELECTION (model dropdown in Chat header)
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
├── "Copilot is seeing noise — secrets, venvs, binaries"
│   └── → .copilotignore (gitignore-style exclusion file at repo root)
│
├── "I need Copilot to query live data (DB, GitHub, CI)"
│   └── → MCP SERVERS (configure mcp.json — connects external tools)
│
├── "I need to review code against project standards before a PR"
│   └── → SKILL: /review-domain-implementation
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

| Dimension | Inline | Inline Chat | Chat | Edits/Agent | Model Selection | Instructions | Prompts | Skills | Agents | `.copilotignore` | MCP Servers |
|-----------|--------|-------------|------|-------------|-----------------|--------------|---------|--------|--------|-----------------|-------------|
| Speed | Instant | Fast | Fast | Medium | N/A (config) | N/A (passive) | Fast | Medium | Medium | N/A (passive) | Medium |
| Scope | Current line/block | Selected code/block | One conversation | Multi-file | All interactions | All interactions | Per invocation | Per invocation | Per invocation | All interactions | All interactions |
| Edits files? | Yes (inline) | Yes (inline diff) | No (shows code) | Yes | No | No | Depends on `mode` | No (procedure only) | Depends on rules | No | No |
| Context awareness | Open tabs + file | Cursor/selection | Explicit references | Full workspace | N/A | Auto-loaded | Explicit | Auto-detected | Full workspace | Auto-loaded | **Live external data** |
| Bundles assets? | No | No | No | No | No | No | No | **Yes** | No | No | No |
| Auto-triggered? | Yes (as you type) | No (`Ctrl+I`) | No | No | No | **Yes** | No | **Yes** | No | **Yes** | **Yes** (in agent mode) |
| Team-shareable? | No | No | No | No | No | Yes (git) | Yes (git) | Yes (git) | Yes (git) | Yes (git) | Yes (git) |
| Sources | Built-in | Built-in | Built-in | Built-in | Built-in | Project/User | Project/User | **Project/Extensions/Built-in** | Project/User | Project | **External servers** |
| Requires setup? | None | None | None | None | None | Write .md files | Write .md files | Write SKILL.md | Write .md files | Write patterns | Configure mcp.json |
| Learning curve | None | Low | Low | Low | Low | Medium | Low | Medium | Medium | Low | Medium |
| Best for | Typing speed | Quick in-place edits | Understanding | Building | Quality/speed tradeoff | Standards | Repeated tasks | Bundled workflows | Role separation | Context filtering | Live data access |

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
│  Ctrl+I        → Open inline chat (in-place edits)       │
│  Ctrl+Shift+I  → Open Copilot Chat panel                 │
│                                                          │
│  SLASH COMMANDS (in Chat or Inline Chat)                 │
│  /explain      → Explain selected code                   │
│  /fix          → Fix selected error                      │
│  /tests        → Generate tests                          │
│  /doc          → Generate documentation                  │
│  /review-domain-implementation → Run review skill        │
│                                                          │
│  PARTICIPANTS (in Chat)                                  │
│  @workspace    → Search whole project                    │
│  @github       → GitHub PRs, issues, reviews             │
│  @vscode       → VS Code settings and extensions         │
│  @planner      → Planning agent (no file edits)          │
│  @fastapi-implementer → Implementation agent             │
│                                                          │
│  CONTEXT REFERENCES (in Chat)                            │
│  #file:path              → Inject a specific file        │
│  #selection              → Currently selected code       │
│  #editor                 → Full active editor tab        │
│  #sym                    → Symbol under cursor           │
│  #terminalLastCommand    → Last terminal output          │
│  #terminalSelection      → Selected terminal text        │
│  #codebase               → Semantic workspace search     │
│                                                          │
│  MODEL SELECTION (Chat panel header dropdown)            │
│  Auto    → Copilot picks best model (default)            │
│  Claude Sonnet 4.6/5 → Complex refactors, long context   │
│  Claude Opus 4.8   → Hardest reasoning tasks             │
│  GPT-5.4 / GPT-5 mini → Balanced coding tasks           │
│  Gemini 2.5 Pro    → Very large context, multi-modal     │
│  BYOK: supply own API key via Copilot CLI ~/.copilot/    │
│                                                          │
│  PROMPTS                                                 │
│  Ctrl+Shift+P → "Chat: Use Prompt"                       │
│                → analyze-jira-ticket                     │
│                → generate-tests                          │
│                → fix-precommit                           │
│                → prepare-pr                              │
│                → workflow                                │
│                                                          │
│  CONTEXT FILTERING                                       │
│  .copilotignore → Exclude secrets, venvs, binaries       │
│                   (gitignore-style, auto-applied)        │
│                                                          │
│  MCP SERVERS (.vscode/mcp.json)                          │
│  postgres   → Live DB queries in agent mode              │
│  github     → PRs, issues, code in context               │
│  sqlite     → Local SQLite queries                       │
│                                                          │
└──────────────────────────────────────────────────────────┘
```
