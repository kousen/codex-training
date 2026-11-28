# Codex Training Exercises

This directory contains hands-on exercises for learning OpenAI Codex.

## Available Exercises

### In Class (about 2 hours total)

1. **Lab 1: Planning and Steering Warm-Up** — [`plan-mode-warmup/`](./plan-mode-warmup/) — Plan, steer, inspect permissions, and use key slash commands (15–20 min)
2. **Lab 2: Refactor Legacy Code** — [`python-refactoring/`](./python-refactoring/) — Add an `AGENTS.md` rule, write characterization tests, and refactor safely (30–40 min)
3. **Lab 3: Agent Skills** — [`skills-creation/`](./skills-creation/) — Create a custom Codex skill for conventional commits (25–30 min)
4. **Lab 4: Hooks Guardrail** — [`hooks-guardrail/`](./hooks-guardrail/) — Block force pushes with a `PreToolUse` hook (15–20 min)
5. **Lab 5: MCP Servers** — [`mcp-context7/`](./mcp-context7/) — Connect Codex to live library documentation via Context7 (15–20 min)

### Take-Home Practice

6. **Lab 6: Spring Boot REST API** — [`java-spring-boot/`](./java-spring-boot/) — Build a complete REST API with Spring Boot (60–90 min)
7. **Lab 7: React TypeScript Forms** — [`react-forms/`](./react-forms/) — Build a production-ready registration form in `react-forms/starter/` (45–60 min)
8. **Lab 8: Multi-Language Microservices** — [`microservices/`](./microservices/) — Build an event-driven microservices architecture (90–120 min)

## Getting Started

Each exercise directory contains:
- `README.md` - Exercise instructions and Codex prompt progression
- `starter/` - Initial code to work with (where applicable; Lab 8 skeletons live directly in `microservices/`)
- `AGENTS.md` - Project context for Codex (most exercises)

Note: These are hands-on exercises where you build the solution using Codex. For Lab 7, work in `react-forms/starter/` (which has its own `AGENTS.md`); the parent directory contains a completed Jest reference app.

## Using Codex for Exercises

### Basic Workflow

```bash
# Navigate to the first lab's starter directory
cd plan-mode-warmup/starter

# Review the AGENTS.md file in the lab folder
cat ../AGENTS.md

# Start Codex
codex

# Follow the exercise README instructions
```

### Tips for Success

1. **Read AGENTS.md first** - Provides context to Codex
2. **Use appropriate profiles** - Development vs production
3. **Start with conservative permissions** - Prefer `workspace-write` with `on-request`
4. **Review generated code** - Never blindly accept
5. **Use MCP for current docs** - Especially for fast-moving libraries
6. **Run tests frequently** - Ensure correctness

## Exercise Completion Checklist

- [ ] Code compiles/runs without errors
- [ ] All tests pass
- [ ] Code follows project conventions
- [ ] Documentation is complete
- [ ] Security best practices followed
- [ ] Performance is acceptable

## Need Help?

- Review the main slides for concept explanations
- Use `codex "explain this error"` for debugging
- Check the exercise README for step-by-step Codex prompts
- Ask in the workshop chat or discussions
