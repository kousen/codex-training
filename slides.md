---
theme: seriph
background: https://images.unsplash.com/photo-1555066931-4365d14bab8c?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80
# addons commented out to avoid dependency issues
# addons:
#   - '@katzumi/slidev-addon-progress'

class: text-center
highlighter: shiki
lineNumbers: false
info: |
  ## OpenAI Codex Training

  By Kenneth Kousen

  Learn more at [KouseniT](https://kousenit.com)
drawings:
  persist: false
transition: slide-left
title: "OpenAI Codex Training"
mdc: true
slidev:
  slide-number: true
  controls: true
  progress: true
css: unocss
---

<style>
.slidev-page-num {
  display: block !important;
  opacity: 1 !important;
  visibility: visible !important;
  position: fixed !important;
  bottom: 1rem !important;
  right: 1rem !important;
  z-index: 100 !important;
  color: #666 !important;
  font-size: 0.875rem !important;
}
</style>

# OpenAI Codex Training

## AI-Powered Software Engineering Agent

<div class="pt-12">
  <span @click="$slidev.nav.next" class="px-2 py-1 rounded cursor-pointer" hover="bg-white bg-opacity-10">
    Press Space for next page <carbon:arrow-right class="inline"/>
  </span>
</div>

---

# Contact Info

Ken Kousen
Kousen IT, Inc.

- ken.kousen@kousenit.com
- https://www.kousenit.com
- https://kousenit.org (blog)
- Social Media:
  - [@kenkousen](https://twitter.com/kenkousen) (twitter)
  - [@kenkousen@foojay.social](https://foojay.social/@kenkousen) (mastodon)
  - [@kousenit.com](https://bsky.app/profile/kousenit.com) (bluesky)
- *Tales from the jar side* (free newsletter)
  - https://kenkousen.substack.com
  - https://youtube.com/@talesfromthejarside

---

# Course Overview

## 5-Hour Hands-On Workshop

<v-clicks>

- Installation and authentication strategies
- Terminal UI and navigation
- Codex app, IDE, and cloud workflows
- Sandbox modes and approval policies
- Real-world coding projects

</v-clicks>

---

# Topics We'll Cover

<v-clicks>

- Advanced TOML configuration
- **Agent Skills** - Reusable workflows
- MCP services integration
- Memory with AGENTS.md
- Hooks, sub-agents, and profiles
- Model selection and local OSS options

</v-clicks>

---

# Prerequisites

<v-clicks>

- Command-line experience
- Basic programming knowledge
- Git familiarity
- Docker (for advanced exercises)

</v-clicks>

---

# Today's Labs

<div class="grid grid-cols-2 gap-10">
<div>

### In class

- **Lab 1**: Planning and Steering (15–20 min)
- **Lab 2**: Python Refactoring (30–40 min)
- **Lab 3**: Skills Creation (25–30 min)
- **Lab 4**: Hooks Guardrail (15–20 min)
- **Lab 5**: MCP with Context7 (15–20 min)

</div>
<div>

### Take-home

- **Lab 6**: Spring Boot REST API (60–90 min)
- **Lab 7**: React TypeScript Forms (45–60 min)
- **Lab 8**: Microservices (90–120 min)

</div>
</div>

Lab time totals roughly 2 hours. Use the search, image input, cloud, enterprise policy, and troubleshooting slides for Q&A.

---

# Choosing a Codex Surface

*OpenAI Codex is a coding agent across CLI, App, IDE, and Cloud.*

<v-clicks>

- **CLI** for speed, SSH, automation, and terminal-native workflows
- **IDE extension** for editor-local changes and inline context
- **App** for visual review, parallel threads, worktrees, and browser inspection
- **Cloud** for long-running background work
- **MCP** when the agent needs live docs, services, or custom tools

</v-clicks>

---

# Core Capabilities at a Glance

<div class="grid grid-cols-2 gap-10">
<div>

### Everyday Coding

- Frontier OpenAI models plus local OSS options
- Built-in safety with sandbox modes and approval policies
- Rich TOML configuration and per-file profiles
- Session persistence, resumption, and forking

</div>
<div>

### Automation & Extensibility

- Project memory with `AGENTS.md`
- Reusable Agent Skills and lifecycle hooks
- Model Context Protocol (MCP) integration
- Headless execution (`codex exec`) for CI/CD

</div>
</div>

---

# Authentication Options

<v-clicks>

## ChatGPT Account (Recommended)
- Uses your ChatGPT account login
- Required for some Codex surfaces and model availability
- Simplified login flow

## API Key
- Direct API access
- Pay-per-use pricing
- Some Codex app/cloud features and models may not be available

</v-clicks>

---

# Model Support

<v-clicks>

- <span style="color: #00D4FF">**GPT-6.2-Sol**</span> - Current default; go-to model for agentic coding (500K context)
- <span style="color: #00D4FF">**GPT-6.2-Astra**</span> - Most capable, for complex work · **GPT-6.1-Terra** - visual tasks and computer use
- <span style="color: #00D4FF">**GPT-6-Luna**</span> - Fast scoped work and lighter sub-agent tasks
- <span style="color: #00D4FF">**GPT-6.1-Sol, GPT-6-Astra / Sol**</span> - Previous models, still available
- <span style="color: #00D4FF">**GPT-5.6**</span> - Legacy; Sol and Terra retire December 23, 2026
- Codex picks your account's default model — check it with `/model`
- Local OSS models through Ollama or LM Studio
- Use `/model` in the TUI — or `codex debug models` for the full catalog

</v-clicks>

---

# Installation Methods

```bash
# Official install script (macOS/Linux)
curl -fsSL https://chatgpt.com/codex/install.sh | sh

# NPM
npm install -g @openai/codex

# Homebrew (macOS/Linux)
brew install --cask codex

# Verify installation
codex --version
```

Direct binaries are also published at `https://github.com/openai/codex/releases`.

---

# Configuration Locations

<v-clicks>

- **Config**: `~/.codex/config.toml`
- **Skills**: `~/.agents/skills/` (user) and `.agents/skills/` (repo)
- **Hooks**: `~/.codex/hooks.json`
- **Logs**: `~/.codex/log/`

</v-clicks>

---

# ChatGPT Account Login

```bash
# Interactive login
codex login

# Device-auth login for remote servers
codex login --device-auth
```

---

# API Key Authentication

```bash
# Set environment variable
export OPENAI_API_KEY="your-key"

# Store it with Codex
printenv OPENAI_API_KEY | codex login --with-api-key
```

Do not put API keys directly in `config.toml`.

---

# Starting Codex

```bash
# Interactive mode (default)
codex

# Quick smoke test / initial prompt
codex "Hello, are you working?"
codex "explain this codebase"

# Execute and exit mode
codex exec "generate a README"
```

---

# Lab 1: Plan the Inventory Fix

**5 minutes** · Open `exercises/plan-mode-warmup/README.md` and follow Part 1.

1. Run the four starter tests, then try the missing-item and discount examples.
2. Ask Codex for a plan that fixes both bugs and waits for your approval.
3. Keep the plan open while we look at permissions and diffs.

What did four passing tests actually establish?

---

# Key Bindings

<v-clicks>

- `Enter` - Submit prompt
- Type while Codex is working to steer it mid-turn
- `Ctrl+C` - Cancel current operation
- `Ctrl+L` - Clear the display (`Ctrl+T` still shows the full transcript)
- `Ctrl+D` - Exit Codex
- `Tab` - Autocomplete, including slash-command arguments (`/mcp lo` → `/mcp login`)
- `/` - Access slash commands

</v-clicks>

---

# Five Commands for Lab 1

| Command | Try it in your inventory session |
| --- | --- |
| `/status` | Check which session and model you are using. |
| `/permissions` | Inspect the sandbox and approval policy before editing. |
| `/model` | See which models your account offers. |
| `/diff` | Inspect what changed after the fix. |
| `/review` | Ask for a second look at the patch. |

Use `/help` to explore the rest. We’ll use `/hooks` in Lab 4.

---

# /diff Command - Review Changes

```diff
--- a/src/main.py
+++ b/src/main.py
@@ -10,7 +10,9 @@ def process_data(input_file):
-    data = json.load(f)
+    with open(input_file, 'r') as f:
+        data = json.load(f)
     return data
```

`1 file changed, 2 insertions(+), 1 deletion(-)` — review line-by-line before approving!

---

# /status Command

Shows live session details inside the TUI:

```text
Model:         gpt-6.2-sol (reasoning medium)
Directory:     ~/work/codex-training/exercises/plan-mode-warmup/starter
Permissions:   workspace-write · on-request
Session ID:    019a...
Context:       15% used · rate limits shown for ChatGPT login
```

---

# /review Command

Launch a read-only code review without modifying your working tree:

```text
# Interactive picker (base branch, uncommitted changes, commit, or custom)
/review

# Review with a specific focus
/review Check for security vulnerabilities and missing edge-case tests
```

From the shell (great for CI and scripts):

```bash
codex review --uncommitted
codex review --base main
codex review --commit HEAD
```

---

# Search Your Codebase

```bash
# Fast text search with ripgrep
rg "TODO"
rg "authenticate"
rg "database connection"
```

<v-clicks>

- Respects .gitignore and runs fast on large repos
- Pipe matches into Codex for follow-up analysis
- Keep the agent focused by sharing only relevant snippets
- Great starting point for exploration and debugging

</v-clicks>

---

# Prompt Engineering Tips

<v-clicks>

## When to Use Each Mode

| Mode | Use Case |
|------|----------|
| Interactive (`codex`) | Exploration, iteration, learning |
| Single prompt (`codex "..."`) | Quick questions, small tasks |
| Exec (`codex exec`) | Automation, CI/CD, scripts |

</v-clicks>

---

# Effective Prompts

<v-clicks>

**Be specific about scope:**
- ❌ "Fix the bugs"
- ✅ "Fix the null pointer exception in UserService.java line 42"

**Provide context:**
- ❌ "Add tests"
- ✅ "Add unit tests for the validateEmail function using Jest"

**State expected outcomes:**
- ❌ "Make it faster"
- ✅ "Optimize the database query to reduce response time below 100ms"

</v-clicks>

---
layout: image-right
image: https://images.unsplash.com/photo-1555949963-ff9fe0c870eb?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80
backgroundSize: cover
---

# Core Features

<div class="text-center mt-20">
  <h2 class="text-4xl font-bold text-white bg-black bg-opacity-60 px-6 py-3 rounded-lg">
    Essential Capabilities
  </h2>
  <p class="text-xl text-white bg-black bg-opacity-60 px-4 py-2 rounded mt-4">
    Master the fundamentals
  </p>
</div>

---

# Sandbox Modes

```mermaid
graph LR
    A[read-only] -->|More Permissive| B[workspace-write]
    B -->|More Permissive| C[danger-full-access]

    A:::safe
    B:::default
    C:::danger

    classDef safe fill:#90EE90,stroke:#333,stroke-width:2px,color:#000
    classDef default fill:#87CEEB,stroke:#333,stroke-width:2px,color:#000
    classDef danger fill:#FFB6C1,stroke:#333,stroke-width:2px,color:#000
```

<v-clicks>

- **read-only** - No file modifications
- **workspace-write** - Default; writes limited to the workspace
- **danger-full-access** - No sandboxing (use carefully!)

</v-clicks>

---

# Approval Policies

<v-clicks>

- **on-request** - Approve risky actions (the interactive default)
- **never** - No approval prompts; best for narrow, non-interactive tasks
- **`--approve-for-me`** - Codex's automatic reviewer decides for you, inside the workspace-write sandbox
- Config also accepts **on-failure** (failures return straight to the model)
- `untrusted` was retired in 0.149 — configs still setting it refuse to load

</v-clicks>

---

# Setting Safety Options

```bash
# Set sandbox mode
codex --sandbox read-only

# Set approval policy (equivalent to approval_policy in config)
codex --ask-for-approval on-request

# Full access only inside an external sandbox you trust
codex --sandbox danger-full-access --ask-for-approval on-request
```

CLI flags override config file settings for the session.

---

# Current Local Defaults

<v-clicks>

- Sandbox controls what Codex can technically access
- Approval policy controls when Codex asks you first
- Network is constrained unless explicitly enabled
- Project `.codex/config.toml` loads only for trusted projects (`codex exec --trust` in a fresh clone)
- `AGENTS.md` gives project and directory-specific guidance

</v-clicks>

---

# Network Access Control

Control network access in sandbox mode:

```toml
# ~/.codex/config.toml
[sandbox_workspace_write]
network_access = true  # Default: false
```

Keep network off for reproducible local tasks. Enable it only when installs,
integration tests, or live documentation require it.

---

# Network Control Benefits

<v-clicks>

- Offline by default for reproducibility
- Allow only specific staging APIs
- Prevent accidental external calls
- Maintain test isolation
- Control data exfiltration

</v-clicks>

---

# Review Changes Before Approving

<v-clicks>

- Codex displays unified diffs automatically
- Use `/diff` to see all pending changes
- Review line-by-line for unintended edits
- Check file statistics (insertions/deletions)
- Catch mistakes before they land in codebase

</v-clicks>

**Pro tip:** Always review diffs for:
- Accidental deletions
- Unrelated file changes
- Security implications

---

# Lab 1: Approve, Steer, and Verify

**10–15 minutes** · Resume Part 2 in the same inventory session.

1. Inspect `/permissions`, then approve or correct the plan.
2. Repeat both bug checks. Ask for regression tests and steer the task.
3. Run the tests and use `/diff` and `/review` to inspect the changes.

Which new assertion would have caught the original discount bug?

---

# Project Memory: AGENTS.md

## Automatic Context Loading

<v-clicks>

- Place <span style="color: #00D4FF">`AGENTS.md`</span> in project root
- Loaded automatically with first prompt
- Configurable size limit (default: 32KB)

</v-clicks>

---

# Example AGENTS.md

```markdown
# Project: E-Commerce Platform

## Tech Stack
- Backend: Node.js + Express
- Database: PostgreSQL
- Frontend: React + TypeScript
```

---

# AGENTS.md Best Practices

<v-clicks>

Keep it focused and current:

```markdown
# Project Context
E-commerce platform, Node.js + PostgreSQL

## Current Sprint
Payment integration with Stripe

## Conventions
- Use async/await, not callbacks
- All API responses follow { data, error } format
- Tests required for all new endpoints
```

Update AGENTS.md as your project evolves!

</v-clicks>

---

# Hierarchical AGENTS.md

```mermaid
graph TD
    A[Root AGENTS.md<br/>Global Rules] --> B[frontend/AGENTS.md<br/>React Conventions]
    A --> C[backend/AGENTS.md<br/>API Patterns]
    A --> D[services/]
    D --> E[payments/AGENTS.md<br/>Payment Logic]
    D --> F[auth/AGENTS.md<br/>Auth Rules]

    style A fill:#FFE5CC,stroke:#333,stroke-width:2px,color:#000
    style B fill:#CCE5FF,stroke:#333,stroke-width:2px,color:#000
    style C fill:#E5CCFF,stroke:#333,stroke-width:2px,color:#000
    style D fill:#FFF,stroke:#333,stroke-width:2px,color:#000
    style E fill:#CCFFE5,stroke:#333,stroke-width:2px,color:#000
    style F fill:#FFCCCC,stroke:#333,stroke-width:2px,color:#000
```

Codex reads guidance from the project root down to the current directory.
Closer files override earlier guidance when instructions conflict.

---

# Context Cascade Benefits

<v-clicks>

- Global rules apply everywhere
- Subfolder rules override parent
- `AGENTS.override.md` takes precedence over `AGENTS.md` in the same directory
- Each team owns their conventions
- Frontend/backend stay independent
- Microservices maintain autonomy

</v-clicks>

---

# Lab 2: Python Refactoring

<v-clicks>

- Objective: Add a project rule in `AGENTS.md`, capture behavior in pytest, refactor file handling & input mutation, and verify the diff
- Timebox: 30–40 minutes
- Workspace: `exercises/python-refactoring/starter`
- Instructions: open `exercises/python-refactoring/README.md`

</v-clicks>

---

# Resume Previous Sessions

```bash
# Open picker to choose a session
codex resume

# Resume the most recent session automatically
codex resume --last

# Resume a specific session by id
codex resume SESSION_ID
```

---

# Session Lifecycle

```mermaid
stateDiagram-v2
    direction LR
    [*] --> New: codex
    New --> Active: Start
    Active --> Suspended: Exit
    Suspended --> Active: Resume
    Active --> Done: Complete
    Done --> [*]
```

**Commands**: `codex`, `codex resume`, `codex resume --last`

---

# Non-Interactive Sessions

```bash
# Run in CI/CD pipeline
codex exec "update dependencies and fix breaking changes"

# Note: For resuming, use the regular command
codex resume
```

---
layout: image-right
image: https://images.unsplash.com/photo-1620712943543-bcc4688e7485?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80
backgroundSize: cover
---

# Configuration & Models

<div class="mt-20">
  <h2 class="text-4xl font-bold text-white bg-black bg-opacity-60 px-6 py-3 rounded-lg">
    Profiles, Models, and Environment
  </h2>
  <p class="text-xl text-white bg-black bg-opacity-60 px-4 py-2 rounded mt-4">
    Match the configuration to the work
  </p>
</div>

---

# Advanced TOML Configuration

```toml
# ~/.codex/config.toml
model_provider = "openai"
approval_policy = "on-request"
sandbox_mode = "workspace-write"
web_search = "cached"
model_reasoning_effort = "medium"
```

---

# Configuration Profiles

## One File per Profile (since 0.134)

Each profile is its own file — `~/.codex/<name>.config.toml` — with **top-level keys**, layered over `config.toml`:

```toml
# ~/.codex/production.config.toml
approval_policy = "on-request"
sandbox_mode = "workspace-write"
```

```toml
# ~/.codex/quick.config.toml
model = "gpt-6-luna"
approval_policy = "never"
sandbox_mode = "read-only"
```

⚠️ Old-style `[profiles.*]` tables inside `config.toml` make the CLI **refuse to start** — if you configured profiles before 0.134, move them out.

---

# Using Profiles

```bash
codex --profile production
codex --profile quick

# Catch stale or misspelled config keys early
codex --strict-config
```

Inside a session, `/config` searches every setting and applies supported changes immediately.

---

# Recommended OpenAI Profiles

```toml
# ~/.codex/quick.config.toml
model = "gpt-6-luna"
model_reasoning_effort = "low"
```

```toml
# ~/.codex/standard.config.toml
model = "gpt-6.2-sol"
model_reasoning_effort = "medium"
```

```toml
# ~/.codex/thorough.config.toml
model = "gpt-6.2-sol"
model_reasoning_effort = "high"
```

---

# Switch Models

```bash
codex --model gpt-6.2-sol
codex --model gpt-6-luna
codex --profile thorough

# What can my account use?
codex debug models
```

---

# Advanced Model Control

Use high reasoning for complex, long-running tasks:

```bash
codex -c model_reasoning_effort='high'
```

Or configure in TOML:
```toml
model_reasoning_effort = "high"  # low/medium/high/xhigh/max/ultra (ultra also delegates to sub-agents)
```

---

# When to Use High Reasoning

<v-clicks>

- Large test suite fixes
- Complex architectural changes
- Multi-file refactoring
- Performance optimizations
- Breaking change migrations

</v-clicks>

---

# Local OSS Models

```bash
codex --oss --local-provider ollama
codex --oss --local-provider lmstudio
```

```toml
# ~/.codex/local.config.toml
model_provider = "ollama"
model = "qwen3.8:27b"            # any tag from `ollama list`
model_context_window = 65536     # Codex has no metadata for local models
sandbox_mode = "workspace-write"
approval_policy = "on-request"
```

---

# Shell Environment Policies

```toml
[shell_environment_policy]
inherit = "core"                                   # all | core | none
exclude = ["OPENAI_API_KEY", "GITHUB_TOKEN"]

[shell_environment_policy.set]
NODE_ENV = "development"
```

- **`all`** — inherit the full parent shell environment
- **`core`** — minimal useful shell environment (best default for local dev)
- **`none`** — empty environment plus explicit `set` variables (best for tightly controlled automation)

---

# Completion Notifications

```toml
# Top-level key — keep above any [table] header in ~/.codex/config.toml
notify = ["notify-send", "Codex", "Task completed"]
```

- Codex invokes the command on completion and passes a JSON payload on stdin
- On macOS, use `osascript` or a small wrapper script
- Keep webhook tokens and secrets in environment variables, not inline arguments

---
layout: image-right
image: https://images.unsplash.com/photo-1558494949-ef010cbdcc31?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80
backgroundSize: cover
---

# Extending Codex

<div class="mt-20">
  <h2 class="text-4xl font-bold text-white bg-black bg-opacity-60 px-6 py-3 rounded-lg">
    Skills, Plugins, and Hooks
  </h2>
  <p class="text-xl text-white bg-black bg-opacity-60 px-4 py-2 rounded mt-4">
    Instructions, scripts, references, and assets
  </p>
</div>

---

# Extension Points

<v-clicks>

- **AGENTS.md** for durable project guidance
- **Skills** for multi-step workflows with resources
- **Plugins** for installable capabilities
- **MCP servers** for live tools and data
- **Hooks** for session events and local automation

</v-clicks>

---

# What Are Agent Skills?

<v-clicks>

- **Reusable instruction bundles** with optional scripts and resources
- **Authoring format** for workflows Codex can discover and invoke
- **Progressive loading**: Only name/description loaded at startup
- **Two invocation modes**: Explicit (<span style="color: #00D4FF">`$skill-name`</span>) or implicit (auto-detect)
- **Plugins** are the installable distribution unit for shared capabilities
- Managed from the CLI: `codex plugin add|list|remove` and `codex plugin marketplace add|list|upgrade`

</v-clicks>

---

# Skill Locations

<v-clicks>

| Scope | Location | Use Case |
|-------|----------|----------|
| **Repository** | <span style="color: #00D4FF">`.agents/skills/`</span> | Team-shared skills |
| **User** | <span style="color: #00D4FF">`~/.agents/skills/`</span> | Personal workflows |
| **Admin** | System-managed | Enterprise policies |
| **System** | Bundled with Codex | Built-in workflows |

Repo skills are discovered from the current directory up to the repo root.

</v-clicks>

---

# Skill Structure

```
my-skill/
├── SKILL.md          # Required: YAML frontmatter + instructions
├── agents/
│   └── openai.yaml   # Optional: metadata, deps, invocation policy
├── scripts/          # Optional: executable code
├── references/       # Optional: documentation
└── assets/           # Optional: templates, resources
```

---

# SKILL.md Format

```yaml
---
name: security-review
description: >
  Perform security analysis. Use when asked about vulnerabilities,
  security audit, or "is this code secure".
---

# Security Review

Analyze codebases for security vulnerabilities...

## Workflow
1. Reconnaissance - identify tech stack
2. Dependency analysis - check for CVEs
3. Code analysis - scan for patterns
4. Generate report - create SECURITY_REVIEW.md
```

---

# Invoking Skills

## Explicit Invocation

```bash
# Use $ prefix to invoke directly
$skill-creator Create a skill for commit messages
$create-plan Design a new authentication system
```

## Implicit Invocation

```bash
# Codex auto-selects based on task match
"Review this code for security vulnerabilities"
# → Automatically invokes security-review skill if installed
```

---

# Built-in Skills

<v-clicks>

- <span style="color: #00D4FF">**$skill-creator**</span> - Bootstrap new skills from description
- <span style="color: #00D4FF">**$skill-installer**</span> - Install skills from catalog
- Additional skills depend on your local installation and plugins

Install additional skills:
```bash
$skill-installer linear    # Linear integration
$skill-installer notion    # Notion integration
```

</v-clicks>

---

# Creating a Skill

```bash
# Use the built-in skill creator
$skill-creator Create a skill that generates
conventional commit messages based on staged changes
```

Codex will:
1. Create the skill folder structure
2. Generate SKILL.md with appropriate metadata
3. Add workflow instructions
4. Suggest reference files if needed

---

# Skill Discovery in Practice

<v-clicks>

- Keep the `description` specific and action-oriented
- Use `$skill-name` when you want to force a skill
- Let implicit invocation handle repeated workflow matches
- Put large examples in `references/`, not `SKILL.md`
- Put deterministic helpers in `scripts/`

</v-clicks>

---

# Custom Prompts (Deprecated)

<v-clicks>

- Markdown files in `~/.codex/prompts/`, invoked as `/prompts:<name>`
- Local to your machine, so they are not shared through the repository
- The official docs now say: "Custom prompts are deprecated. Use skills."
- The templates in this repo's `prompts/` folder still work as starting points
- `prompts/README.md` shows how to move one into a skill

</v-clicks>

---

# Skills vs Prompts

| Aspect | Custom Prompts | Agent Skills |
|--------|---------------|--------------|
| **Location** | `~/.codex/prompts/` | `~/.agents/skills/` |
| **Structure** | Single `.md` file | Folder with resources |
| **Invocation** | Slash commands | `$skill-name` or auto |
| **Resources** | Text only | Scripts, templates, refs |
| **Sharing** | Copy files | Git-friendly folders |

**Recommendation**: Custom prompts are deprecated — write new reusable workflows as skills

---

# Lab 3: Skills Creation

<v-clicks>

- Objective: Create a custom skill using `$skill-creator`
- Timebox: 25–30 minutes
- Task: Build a skill that generates conventional commit messages
- Workspace: `exercises/skills-creation/`
- Instructions: open `exercises/skills-creation/README.md`

</v-clicks>

---

# Hooks

<v-clicks>

- Commands (or MCP tools) that run at lifecycle events — on by default
- **Events** include `PreToolUse`, `PostToolUse`, `PermissionRequest`, `UserPromptSubmit`, `SessionStart`, `SessionEnd`, `SubagentStart`, `SubagentStop`, `Stop`
- **Where**: `~/.codex/hooks.json`, `.codex/hooks.json` in a trusted project, or `[hooks]` in `config.toml`
- New or changed hook definitions are skipped until you review and trust them with `/hooks`
- Admins can restrict to managed hooks: `allow_managed_hooks_only`

</v-clicks>

---

# How a PreToolUse Hook Works

```mermaid
flowchart LR
    M["Model proposes<br/>Bash command"] --> H["PreToolUse Hook<br/>(JSON on stdin)"]
    H -->|exit 0| S["Sandbox &<br/>Approval Check"]
    H -->|exit 2 + stderr| B["Blocked before<br/>command runs"]

    style M fill:#CCE5FF,stroke:#333,color:#000
    style H fill:#FFE5CC,stroke:#333,color:#000
    style S fill:#CCFFE5,stroke:#333,color:#000
    style B fill:#FFB6C1,stroke:#333,color:#000
```

- The hook receives the pending call as JSON on stdin (`tool_name`, `tool_input.command`)
- Exit `0` lets the call continue to the sandbox and approval checks
- Exit `2` with a reason on stderr blocks it before it runs

Treat hooks as a guardrail, not a complete enforcement boundary — sandbox and approval policies still do the real containment.

---

# Registering a PreToolUse Hook

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          { "type": "command",
            "command": "python3 ~/.codex/hooks/block_force_push.py" }
        ]
      }
    ]
  }
}
```

Three levels: the **event**, a **matcher group** (here, shell commands), and the **handlers** that run when it matches.

---

# Lab 4: Hooks Guardrail

<v-clicks>

- Objective: Write a `PreToolUse` hook that blocks `git push --force`
- Timebox: 15–20 minutes
- Test the script by hand, then trust it with `/hooks` and watch Codex get blocked
- Workspace: `exercises/hooks-guardrail/`
- Instructions: open `exercises/hooks-guardrail/README.md`

</v-clicks>

---
layout: image-right
image: https://images.unsplash.com/photo-1451187580459-43490279c0fa?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80
backgroundSize: cover
---

# Model Context Protocol

<div class="mt-20">
  <h2 class="text-4xl font-bold text-white bg-black bg-opacity-60 px-6 py-3 rounded-lg">
    MCP Integration
  </h2>
  <p class="text-xl text-white bg-black bg-opacity-60 px-4 py-2 rounded mt-4">
    Extend Codex with external tools and data
  </p>
</div>

---

# What Is MCP?

An open protocol that connects AI tools to external data sources and services.

<v-clicks>

- **Problem**: LLMs only know what's in their training data
- **Solution**: MCP lets them call external tools at runtime
- **Analogy**: Like USB for AI — a standard way to plug in capabilities
- **Adopted by**: Codex, Claude Code, Cursor, VS Code, and others

</v-clicks>

---

# How MCP Works

**A pytest documentation lookup in Lab 5**

| Codex CLI request | Context7 response |
| --- | --- |
| Discover tools with `tools/list` | Tool names and input schemas |
| Call `resolve-library-id` for pytest | Matching libraries and their IDs |
| Call `query-docs` with the selected ID and a question about `tmp_path` | Documentation excerpts and source links |

Open the cited example before asking Codex to write the test.

---

# MCP Concepts

| Concept | Description |
|---------|-------------|
| **Server** | A process that exposes tools (runs locally or remotely) |
| **Tool** | A function the server provides (e.g., "query-docs") |
| **Transport** | How Codex talks to the server: **stdio** (local) or **HTTP** (remote) |
| **Discovery** | On startup, Codex asks each server what tools it has |
| **Invocation** | During a conversation, Codex calls tools when relevant |

---

# Two Transport Types

### stdio (Local Process)

Codex launches the server as a child process; they communicate over stdin/stdout.

```toml
[mcp_servers.context7]
command = "npx"
args = ["-y", "@upstash/context7-mcp"]
```

### HTTP (Remote Server)

Codex connects to a running server over the network.

```toml
[mcp_servers.context7-remote]
url = "https://mcp.context7.com/mcp"
# If auth is required:
# bearer_token_env_var = "CONTEXT7_API_KEY"
```

---

# Adding MCP Servers to Codex

### CLI Command (Recommended)

```bash
codex mcp add context7 -- npx -y @upstash/context7-mcp
```

### Verify

```bash
codex mcp list
```

### Remove

```bash
codex mcp remove context7
```

---

# Configuration in config.toml

The `codex mcp add` command writes to `~/.codex/config.toml`:

```toml
[mcp_servers.context7]
command = "npx"
args = ["-y", "@upstash/context7-mcp"]
```

### Optional Settings

```toml
[mcp_servers.context7]
command = "npx"
args = ["-y", "@upstash/context7-mcp"]
startup_timeout_sec = 15   # Abort if server takes too long to start
tool_timeout_sec = 30      # Abort if a tool call takes too long
enabled = true             # Toggle without removing config
```

---

# User-Level vs Project-Level

### User-Level (default)

Available in all projects. Stored in `~/.codex/config.toml`.

```bash
codex mcp add context7 -- npx -y @upstash/context7-mcp
```

### Project-Level

Only available in this project. Stored in `.codex/config.toml`.

```toml
[mcp_servers.context7]
command = "npx"
args = ["-y", "@upstash/context7-mcp"]
startup_timeout_sec = 20
tool_timeout_sec = 60
```

Project-level is useful when a server is specific to one codebase (e.g., a database server for that project's schema).

---

# Context7: Live Documentation

Context7 is an MCP server that fetches up-to-date library documentation.

<v-clicks>

- **Two tools**: `resolve-library-id` and `query-docs`
- **Thousands of libraries**: React, Spring Boot, Zod, pytest, and more
- **Authentication optional in many setups**: Use environment variables if your setup requires a key
- **Why it matters**: Codex uses current APIs instead of stale training data

</v-clicks>

---

# Context7 in Action

In the Lab 2 processor directory, ask:

```text
Use Context7 to find the pytest documentation for tmp_path.
Show the source and explain how to use the fixture to test
load_and_process with a JSON file created by the test.
```

Watch for the library lookup and documentation query. Check the cited example
before asking Codex to write the test.

---

# More MCP Server Examples

Forward host secrets with `env_vars` (never hardcode tokens in `config.toml`):

### Remote HTTP Server (Bearer Token from Env)

```toml
[mcp_servers.github]
url = "https://api.githubcopilot.com/mcp/"
bearer_token_env_var = "GITHUB_PERSONAL_ACCESS_TOKEN"
```

### Local stdio Server (Forwarded Env Vars)

```toml
[mcp_servers.internal-tools]
command = "npx"
args = ["-y", "@myorg/internal-mcp"]
env_vars = ["INTERNAL_API_TOKEN", "DATABASE_URL"]
```

---

# MCP Startup Guardrails

Prevent flaky servers from freezing Codex:

```toml
[mcp_servers.internal-tools]
command = "npx"
args = ["-y", "@myorg/internal-mcp"]
startup_timeout_sec = 15  # Abort after 15 seconds
```

<v-clicks>

- Clean abort when servers fail to boot
- Prevents entire session from freezing
- Clear error messages on configuration issues

</v-clicks>

---

# MCP Architecture

```mermaid
flowchart TB
    YOU[You / CI via codex exec] --> CM[Codex CLI as MCP client]

    CM --> C7[Context7]
    CM --> GH[GitHub]
    CM --> PG[PostgreSQL]
    CM --> Custom[Custom Server]

    style YOU fill:#FF6B6B,stroke:#333,stroke-width:2px,color:#000
    style CM fill:#4ECDC4,stroke:#333,stroke-width:2px,color:#000
    style C7 fill:#95E1D3,stroke:#333,stroke-width:2px,color:#000
    style GH fill:#95E1D3,stroke:#333,stroke-width:2px,color:#000
    style PG fill:#95E1D3,stroke:#333,stroke-width:2px,color:#000
    style Custom fill:#95E1D3,stroke:#333,stroke-width:2px,color:#000
```

---

# Lab 5: MCP Servers with Context7

<v-clicks>

- Objective: Configure an MCP server and use live documentation in prompts
- Timebox: 15–20 minutes
- Pre-req: Node.js 20.18.1+ with npx and internet access
- Workspace: `exercises/python-refactoring/starter/` from Lab 2
- Instructions: open `exercises/mcp-context7/README.md`

</v-clicks>

---

# Custom MCP Servers (Overview)

Use the official SDK (`@modelcontextprotocol/sdk` or Python `mcp`) to expose internal tools:

```javascript
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { z } from 'zod';

const server = new McpServer({ name: 'custom-tools', version: '1.0.0' });

server.registerTool('lookup_ticket', { inputSchema: { id: z.string() } }, async ({ id }) => ({
  content: [{ type: 'text', text: `Ticket ${id}: Open` }],
}));

await server.connect(new StdioServerTransport());
```

---

# Registering a Custom MCP Server

Add it to `~/.codex/config.toml`, or to `.codex/config.toml` for one project:

```toml
[mcp_servers.custom]
command = "node"
args = ["./custom-mcp-server.js"]
```

Or from the command line:

```bash
codex mcp add custom -- node ./custom-mcp-server.js
codex mcp list
```

---
layout: image-right
image: https://images.unsplash.com/photo-1488590528505-98d2b5aba04b?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80
backgroundSize: cover
---

# Advanced Features

<div class="mt-20">
  <h2 class="text-4xl font-bold text-white bg-black bg-opacity-60 px-6 py-3 rounded-lg">
    Beyond the Terminal Session
  </h2>
  <p class="text-xl text-white bg-black bg-opacity-60 px-4 py-2 rounded mt-4">
    Automation, sub-agents, cloud, and the app
  </p>
</div>

---

# Calling Codex from Other Tools

`codex mcp-server` was removed in 0.154 — other tools now run Codex **headless**:

```bash
codex exec --sandbox read-only "Explain the failing test in src/"
codex exec --json -o result.md "Summarize this repo's build"
codex review --base main       # Non-interactive code review
```

<v-clicks>

- CI/CD pipelines call `codex exec` directly
- Other agents (e.g. Claude Code) shell out to `codex exec` / `codex review`
- Codex still applies its sandbox and approval policies
- `--json` and `-o` give the caller machine-readable output

</v-clicks>

---

# CI/CD & Automation

<v-clicks>

- GitHub Actions example lives in repo (<span style="color: #00D4FF">`.github/workflows/codex-review.yml`</span>)
- Typical steps: checkout → install Codex → authenticate → <span style="color: #00D4FF">`codex exec`</span> → upload artifacts
- Cron ideas: weekly security sweep, dependency refresh, monthly cleanup
- Guardrails: run on branches, review PRs before merge, notify on failures

</v-clicks>

---

# CI/CD Pipeline Examples

```bash
# Fail-fast pipeline
git pull && \
codex exec "migrate database schema" && \
npm test
```

```bash
# Weekly cron example
0 2 * * 1 cd /path/to/repo && \
  codex exec "weekly security audit"
```

```bash
# Chain commands to stop on failure
npm install && \
codex exec "fix any TypeScript errors" && \
npm run build
```

---

# Git Hooks

```bash
#!/bin/bash
# .git/hooks/pre-push (prefer pre-push or CI over blocking every commit)
codex review --base main
```

Or run a scoped read-only check on staged changes:

```bash
git diff --cached | codex exec -p quick -s read-only \
  "Check this staged diff for obvious bugs or leaked secrets"
```

Remember: LLM hooks add latency and require network/credits — keep them fast or run them in CI.

---

# Make Integration

```makefile
review:
	codex exec "Review all changes since last commit"

generate-tests:
	codex exec "Generate missing unit tests"
```

---

# VS Code Integration

```json
{
  "tasks": [{
    "label": "Codex Review",
    "type": "shell",
    "command": "codex exec 'Review ${file} for issues'"
  }]
}
```

---

# Sub-Agents

Codex can delegate parts of a task to sub-agents that work in their own threads.

```toml
# ~/.codex/config.toml
[agents]
enabled = true     # on by default
max_threads = 6
max_depth = 2
```

<v-clicks>

- `[features] multi_agent` is deprecated — use `[agents] enabled`
- `model_reasoning_effort = "ultra"` also delegates to sub-agents
- A lighter model such as GPT-6-Luna suits scoped sub-agent tasks
- `SubagentStart` and `SubagentStop` hooks fire for each one

</v-clicks>

---

# Codex Cloud (Reference)

Use your cloud environment ID for `ENV_ID` and the returned task ID for `TASK_ID`.

```bash
# Launch a cloud task
codex cloud exec --env "$ENV_ID" "Refactor authentication module"

# Check task status
codex cloud status "$TASK_ID"

# List running tasks
codex cloud list

# Inspect and apply results
codex cloud diff "$TASK_ID"
codex cloud apply "$TASK_ID"
```

---

# Codex Cloud Benefits

<v-clicks>

- **Background execution** - Free up your terminal
- **Parallel tasks** - Run multiple jobs simultaneously
- **Persistent environments** - Pre-configured workspaces
- **Team collaboration** - Share environments and results
- **Long-running jobs** - Multi-hour refactoring sessions

</v-clicks>

---

# IDE Extensions

<v-clicks>

Codex integrates with popular IDEs:

- **VS Code** - Full extension in marketplace
- **Cursor** - Native Codex support
- **Windsurf** - Integrated workflows

All extensions support:
- Skills and MCP servers
- Project-local configuration
- Same approval policies as CLI

</v-clicks>

---

# The Codex App

Standalone desktop application for visual Codex workflows

<v-clicks>

- Work in local projects, isolated worktrees, or cloud tasks
- Share MCP configuration and skills with the CLI and IDE
- Review diffs visually before accepting changes
- Useful for parallel threads and frontend/browser inspection

</v-clicks>

---

# Codex App: Key Features

<v-clicks>

- **Multi-agent parallelism** — run multiple agents simultaneously, each in its own thread
- **Worktree isolation** — keep experimental changes separate
- **Visual diff review** — inspect and stage changes deliberately
- **Computer use** — inspect browser and desktop UI when needed
- **Cloud handoff** — run long tasks away from your terminal

</v-clicks>

---

# CLI vs App: When to Use Which

| Aspect | Codex CLI | Codex App |
|--------|-----------|-----------|
| **Interface** | Terminal | Desktop GUI |
| **Multi-project** | Terminal tabs | Visual thread list |
| **Diff review** | Basic | Inline with comments |
| **Computer use** | Limited | Built-in app/browser control |
| **Worktrees** | `--worktree` flag or in-session tools | First-class workflow |
| **Remote/SSH** | Supported | Not supported |
| **Speed** | Faster | Slightly heavier |

**Use both**: CLI for speed and remote work, App for visual management and parallel agents

---

# Computer Use Safety

<v-clicks>

- Keep the task narrow and stay present
- Close sensitive apps and tabs before granting access
- Review permission prompts carefully
- Be cautious with signed-in browser sessions
- Cancel if Codex focuses the wrong window or website

</v-clicks>

---

# Enterprise Features (Reference)

<v-clicks>

- **MDM Configuration** - Managed settings on macOS via MDM profiles
- **Admin-scoped Skills** - Organization-wide skill deployment
- **Requirements.toml** - Enforce policies across teams
- **Retention** - Verify coverage for the workspace, surface, and features in use
- **Audit Logging** - Track all agent actions

</v-clicks>

---

# Requirements.toml

Enforce organizational policies:

```toml
# /etc/codex/requirements.toml (UNIX)
# or via MDM (macOS)

allowed_sandbox_modes = ["read-only", "workspace-write"]
allowed_approval_policies = ["on-request"]
allowed_web_search_modes = ["disabled", "cached"]

```

---
layout: image-right
image: https://images.unsplash.com/photo-1516321318423-f06f85e504b3?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80
backgroundSize: cover
---

# Best Practices

<div class="text-center mt-20">
  <h2 class="text-4xl font-bold text-white bg-black bg-opacity-60 px-6 py-3 rounded-lg">
    Professional Workflows
  </h2>
  <p class="text-xl text-white bg-black bg-opacity-60 px-4 py-2 rounded mt-4">
    Enterprise-ready patterns
  </p>
</div>

---

# Sandbox by Environment

```toml
# ~/.codex/dev.config.toml (staging is the same)
sandbox_mode = "workspace-write"
approval_policy = "on-request"
```

```toml
# ~/.codex/prod.config.toml
sandbox_mode = "read-only"
approval_policy = "on-request"
```

Select one with `codex --profile dev` or `codex --profile prod`.

---

# Security Guidelines

<v-clicks>

- Never store API keys in config files
- Use environment variables for secrets
- Use `read-only` for reviews and audits
- Enable approval for risky actions
- Regular audit of generated code
- Restrict network access in sandbox

</v-clicks>

---

# Project AGENTS.md

```markdown
# Team: Platform Engineering
## Conventions
- PR reviews required for all changes
- Follow company style guide
- Security scanning mandatory
- 80% test coverage minimum
```

---

# Shared Skills

```
your-repo/
└── .agents/skills/
    ├── pr-review/SKILL.md
    └── release-notes/SKILL.md
```

Repo skills are committed with the code, so a `git pull` updates them for the whole team.

---

# Optimization Tips

<v-clicks>

- Use GPT-6-Luna for simple, scoped tasks
- Use `/compact` or start a fresh session (`/new`) when context grows noisy
- Batch related small checks into one clear prompt
- Use local models for offline or privacy-sensitive work

</v-clicks>

---
layout: image-left
image: https://images.unsplash.com/photo-1498050108023-c5249f4df085?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80
backgroundSize: cover
---

# Take-Home Labs

<div class="mt-20">
  <h2 class="text-4xl font-bold text-white bg-black bg-opacity-70 px-6 py-3 rounded-lg">
    More Practice
  </h2>
  <p class="text-xl text-white bg-black bg-opacity-70 px-4 py-2 rounded mt-4">
    Work through these after class
  </p>
</div>

---

# Take-Home Labs Overview

Each lab includes starter code, a prompt progression, a checklist, and stretch challenges:

| Lab | Topic | Timebox | Workspace in `exercises/` |
| --- | --- | --- | --- |
| **6** | Spring Boot 3 Task Management API | 60–90 min | `java-spring-boot/starter` |
| **7** | React + TypeScript + Zod Registration Form | 45–60 min | `react-forms/starter` |
| **8** | Multi-Language Event-Driven Microservices | 90–120 min | `microservices` |

For Lab 7, build in `react-forms/starter/` and compare with the completed app in the parent directory.

---

# Take-Home: Advanced Challenges

<v-clicks>

- **Database Migration**: Use Codex + MCP tools to modernize a legacy schema
- **AI Code Review**: Automate PR reviews using `.github/workflows/codex-review.yml`
- **Full-Stack Capstone**: Combine Labs 6–8 into a production-style application

These build on the core labs and can be explored as time permits.

</v-clicks>

---
layout: image-right
image: https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80
backgroundSize: cover
---

# Troubleshooting (Reference)

<div class="mt-20">
  <h2 class="text-4xl font-bold text-white bg-black bg-opacity-60 px-6 py-3 rounded-lg">
    Common Issues
  </h2>
  <p class="text-xl text-white bg-black bg-opacity-60 px-4 py-2 rounded mt-4">
    Solutions and workarounds
  </p>
</div>

---

# Authentication Failures

```bash
# Clear cached credentials
codex logout

# Re-authenticate
codex login --device-auth
```

---

# Sandbox Errors

```bash
# Confirm sandbox configuration
grep sandbox_mode ~/.codex/config.toml

# If the workspace is intentionally disposable
codex --sandbox danger-full-access --ask-for-approval on-request
```

---

# MCP Connection Issues

```bash
# Confirm the server is registered and enabled
codex mcp list

# Enable debug logging
RUST_LOG=trace codex
```

---

# Context Limit Errors

<v-clicks>

**Symptoms**: "Context window exceeded", slow or unfocused responses

**Solutions**:
- Compact the current thread with `/compact`
- Start a clean thread with `/new` (or a new terminal)
- Break large tasks into smaller, scoped prompts
- Trim verbose files or adjust `project_doc_max_bytes` for `AGENTS.md`

</v-clicks>

---

# Model Availability Issues

```bash
# In the TUI, use /model to inspect or switch models

# Pick an explicit model from your catalog (codex debug models)
codex --model <name-from-your-catalog>

# Verify API connectivity
curl -I https://api.openai.com/v1/models
```

---

# Common Error Messages

| Error | Cause | Fix |
|-------|-------|-----|
| "Token expired" | Auth timeout | `codex login` again |
| "Rate limited" | Too many requests | Wait or use smaller model |
| "Sandbox denied" | Permission blocked | Adjust sandbox mode |

---

# Detailed Logging & Locations

```bash
# Enable debug or trace logs
RUST_LOG=debug codex
RUST_LOG=trace codex
```

- **Interactive**: `~/.codex/log/codex-tui.log`
- **Non-interactive (`codex exec`)**: stderr (redirect with shell operators)
- **First check**: run `codex doctor` (or `codex doctor --json` for redacted bug reports)

---

# Diagnostics Workflow

<v-clicks>

- Run `codex doctor` first to catch install, config, auth, and MCP issues
- Reproduce with a narrow prompt
- Inspect `~/.codex/log/codex-tui.log` (`RUST_LOG=debug` or `trace`)
- Temporarily disable optional MCP servers if startup is flaky
- Capture command, model, sandbox, approval policy, and error text

</v-clicks>

---

# Log Analysis

```bash
# Filter JSON logs for errors
cat ~/.codex/log/codex-tui.log | jq 'select(.level == "error")'

# Monitor in real-time
tail -f ~/.codex/log/codex-tui.log | grep ERROR
```

---

# Web Search Capabilities (Reference)

```bash
# One-off run with live web search enabled
codex --search "latest Spring Boot validation guidance"
```

<v-clicks>

- `web_search = "cached"` uses Codex's maintained index
- `web_search = "live"` fetches current web data
- `web_search = "disabled"` disables the web search tool
- Prefer official docs for APIs, SDKs, and product behavior
- Use MCP documentation servers when they are available

</v-clicks>

---

# Using Web Search

```bash
# In interactive mode, Codex can search the web
codex
> "Search official docs for the current React Hook Form API"
> "Find Python async/await best practices"
> "What changed in Spring Boot validation docs?"
```

<v-clicks>

- Ask for current sources explicitly when accuracy matters
- Use live search for unstable or recent information
- Use cached or disabled search for reproducible coding work

</v-clicks>

---

# Image Inputs (Reference)

Attach screenshots and design specs for visual context:

```bash
# From command line
codex -i screenshot.png "Explain this error"
codex -i mockup.png "Implement this design"
codex -i diagram.png "Generate code for this architecture"

# Multiple images
codex -i error.png -i logs.png "Debug this issue"
```

---

# Image Input Use Cases

<v-clicks>

- **Debug UI errors** - Share error dialogs, stack traces
- **Implement designs** - Convert mockups to code
- **Analyze diagrams** - Generate from architecture docs
- **Review screenshots** - Identify accessibility issues
- **Compare outputs** - "Why does this look different?"

Paste images directly in the TUI composer!

</v-clicks>

---

# Migrating from Other AI Tools

| Coming From | Where It Maps in Codex |
| --- | --- |
| **Claude Code** | `CLAUDE.md` → `AGENTS.md` · skills & MCP configs carry over cleanly |
| **GitHub Copilot** | Reusable instructions/snippets → Agent Skills in `.agents/skills/` |
| **Cursor / Windsurf** | Rules & project context → `AGENTS.md` + per-file profiles + MCP servers |

---

# Essential Commands

```bash
# Basic usage
codex                          # Interactive mode
codex exec "prompt"            # Execute task & exit
codex resume                   # Resume session picker
codex resume --last            # Resume most recent session
codex update                   # Update Codex CLI
codex doctor                   # Diagnose install, config, auth, runtime
```

---

# Slash Commands (Reference)

<div class="grid grid-cols-2 gap-10">
<div>

- `/status` - Session info and token usage
- `/diff` - Review pending changes
- `/review` - Review without editing
- `/model` - Inspect or switch model
- `/permissions` - Sandbox and approvals
- `/config` - Search and change settings

</div>
<div>

- `/fast` - Toggle fast/standard mode
- `/presets` - Save and reuse prompts in ten slots
- `/fork` and `/side` - Split work into separate threads
- `/hooks` - Review, trust, or disable hooks
- `/mcp`, `/skills`, `/plugins` - Inspect extensions

</div>
</div>

`/help` lists everything your version supports.

---

# Configuration Commands

```bash
codex --profile production            # Use profile (~/.codex/production.config.toml)
codex --sandbox read-only             # Set sandbox
codex --ask-for-approval on-request   # Set approval (on-request | never)
codex --approve-for-me                # Automatic review approves on your behalf
codex --strict-config                 # Fail fast on stale/unknown config keys
```

---

# Advanced Commands

```bash
codex mcp list                 # List MCP servers
codex mcp login server-name    # OAuth login (or /mcp login <name> in a session)
codex cloud exec --env "$ENV_ID" "prompt"      # Launch a cloud task
codex cloud diff <task-id>     # Review cloud task changes
codex cloud apply <task-id>    # Apply cloud task changes locally
codex review --base main       # Review your branch against main
codex exec --json -o out.md "…"  # Machine-readable run for CI
```

---

# Key Files & Course Repo

- **Config**: `~/.codex/config.toml` (plus `~/.codex/<name>.config.toml` profiles)
- **Skills**: `~/.agents/skills/` (user) and `.agents/skills/` (repo)
- **Hooks**: `~/.codex/hooks.json` and trusted `.codex/hooks.json`
- **Memory**: `./AGENTS.md` (and `AGENTS.override.md`)
- **Logs**: `~/.codex/log/`
- **Course Materials & Labs**: [github.com/kousen/codex-training](https://github.com/kousen/codex-training)

---

# Official Resources & Community

## Official Documentation
- [Codex Documentation](https://learn.chatgpt.com/docs) (`developers.openai.com/codex` redirects)
- [Codex CLI](https://learn.chatgpt.com/docs/codex/cli) · [Codex App](https://learn.chatgpt.com/docs/app) · [MCP](https://learn.chatgpt.com/docs/extend/mcp) · [Agent Skills](https://learn.chatgpt.com/docs/build-skills)
- [Codex GitHub Repository](https://github.com/openai/codex) · [Skills Catalog](https://github.com/openai/skills)

## Specifications & Community
- [agentskills.io](https://agentskills.io) · [Model Context Protocol](https://modelcontextprotocol.io) · [MCP Registry](https://modelcontextprotocol.io/registry)
- [Codex Discussions](https://github.com/openai/codex/discussions) (feature requests & Q&A) · Issues for bugs

---

# Thank You!

<div class="text-center">

## Questions?

<div class="pt-12">
  <span class="text-6xl"><carbon:logo-github /></span>
</div>

**Kenneth Kousen**
*Author, Speaker, Java & AI Expert*

[kousenit.com](https://kousenit.com) | [@kenkousen](https://twitter.com/kenkousen)

</div>
