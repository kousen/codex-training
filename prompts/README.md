# Codex Custom Prompts

This directory contains custom prompt templates for use with OpenAI Codex CLI.

> **Deprecated upstream.** The official Codex docs now say "Custom prompts are
> deprecated. Use skills." These templates still work as starting points; see
> the migration section below to turn one into a skill.

## Installation

Copy these files to your Codex prompts directory:

```bash
cp -r prompts/* ~/.codex/prompts/
```

## Available Prompts

### `/refactor`
Refactors code following clean code principles.

### `/security-audit`
Performs comprehensive security analysis with severity ratings.

### `/test-gen`
Generates unit tests with 80% coverage target.

### `/pr-review`
Reviews code like a senior engineer would.

### `/api-upgrade`
Migrates code to use latest API versions.

### `/perf-fix`
Analyzes and optimizes performance bottlenecks.

## Usage (Legacy)

After installing, invoke these prompts in an interactive Codex session with `/prompts:<name>`:

```bash
# Interactive mode
codex
> /prompts:security-audit
```

## Note on Arguments

Custom prompts do not support parameterized arguments like `$ARGUMENTS`.
See `scripts/review-file.sh` for a shell wrapper using `codex exec`, or migrate
the workflow to an Agent Skill.

---

## Prompts vs Skills

**Custom prompts are deprecated.** Write all new reusable workflows as **Agent Skills** (`~/.agents/skills/` or repo-level `.agents/skills/`):

| Aspect | Custom Prompts (Deprecated) | Agent Skills (Recommended) |
|--------|-----------------------------|----------------------------|
| **Location** | `~/.codex/prompts/` | `~/.agents/skills/` or `.agents/skills/` |
| **Structure** | Single `.md` file | Directory with `SKILL.md` + resources |
| **Invocation** | `/prompts:<name>` | `$skill-name` or auto-detected |
| **Resources** | Text only | Scripts, templates, reference docs |
| **Sharing** | Local to one machine | Git-friendly directory |

### Migrating to Skills

To convert one of these templates to a skill:

```bash
# Use the built-in skill creator
$skill-creator Convert prompts/security-audit.md into a reusable skill

# Or manually create:
mkdir -p ~/.agents/skills/security-audit
cp prompts/security-audit.md ~/.agents/skills/security-audit/SKILL.md
# Add YAML frontmatter (name + description) to SKILL.md
```

See the [Agent Skills documentation](https://learn.chatgpt.com/docs/build-skills) for details.
