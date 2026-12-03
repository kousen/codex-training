# Codex CLI Training Materials

This repository contains training materials for a 5-hour hands-on workshop on OpenAI Codex CLI.

## Project Context

- **Purpose**: Professional training course for developers learning Codex CLI
- **Audience**: Developers with command-line experience, basic programming knowledge
- **Format**: Slidev presentation + hands-on exercises
- **Current Codex Version**: v0.172+ (November 2026) — releases ship ~weekly, so prefer "latest" over pinning a patch

## Key Files

| File | Purpose |
|------|---------|
| `slides.md` | Main Slidev presentation (about 130 slides) |
| `exercises/*/README.md` | Lab instructions for each exercise |
| `exercises/*/starter/` | Starting code for students |
| `exercises/*/AGENTS.md` | Project context for Codex |
| `config-examples/*.toml` | Sample configuration files |
| `docs/TROUBLESHOOTING.md` | Common issues and solutions |
| `docs/MODEL-SELECTION.md` | Model cost/performance guide |

## Technology Stack

- **Slides**: Slidev (Vue-based presentation framework)
- **Lab 1**: Python 3.11+, pytest (`plan-mode-warmup`, in class — split between planning and verifying)
- **Lab 2**: Python 3.11+, pytest (`python-refactoring`, in class)
- **Lab 3**: Codex Skills (`skills-creation`, `SKILL.md` format, in class)
- **Lab 4**: Hooks (`hooks-guardrail`, `PreToolUse` guardrail in Python, in class)
- **Lab 5**: MCP Servers (`mcp-context7`, live documentation; reuses Lab 2 processor, in class)
- **Lab 6**: Java 17, Spring Boot 3.2, Maven (`java-spring-boot`, take-home)
- **Lab 7**: React 19, TypeScript, Vite, Vitest, React Hook Form, Zod (`react-forms`, take-home)
- **Lab 8**: Docker, RabbitMQ, PostgreSQL, MongoDB, Node/Python/Go/Java (`microservices`, take-home)

In class: Labs 1–5 (about 2 hours total). Take-home: Labs 6–8.

## Important Notes

### Model Names (November 2026)
- `gpt-6.2-sol` - Current default model, 500K context (confirm per account with `/model`)
- `gpt-6.2-astra` - Most capable model; `gpt-6.1-terra` - visual tasks and computer use
- `gpt-6-luna` - Fast, low-cost option for light tasks and sub-agents
- `gpt-6.1-sol`, `gpt-6-astra`, `gpt-6-sol` - Previous models, still available
- `gpt-5.6-sol`, `gpt-5.6-terra`, `gpt-5.6-luna` - Legacy; Sol and Terra retire December 23, 2026

(Retired since the course was written: `gpt-5.5`, `gpt-5.4`, `gpt-5.4-mini`, `gpt-5.3-codex-spark`, `gpt-5.3-codex`, `gpt-5.2-codex`, `gpt-5.1-codex-max`, `codex-mini-latest`.)

### Installation
```bash
brew install --cask codex  # NOT 'brew install codex'
```

### Dependency Alerts
Dependabot alerts are not part of any lab - fix them (merge the Dependabot PR, or add an npm `overrides` entry for transitive packages) rather than leaving them open. Run the affected project's tests and build before merging.

## When Modifying

1. **Slides**: Keep model names current, verify installation commands
2. **Exercises**: Each has its own AGENTS.md - update if requirements change
3. **Config examples**: Must use current TOML syntax and model names
4. **Exports**: CI automatically builds the PDF release and GitHub Pages site on push to `main`; locally run `npm run export-pdf` (`*.pdf` is gitignored)

## Commands

```bash
# Start slides locally
npm run dev

# Export slides locally (CI publishes the rolling PDF release)
npm run export-pdf

# Run specific exercise
cd exercises/java-spring-boot/starter
mvn spring-boot:run
```
