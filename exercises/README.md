# Codex Training Exercises

This directory contains hands-on exercises for learning OpenAI Codex.

## Available Exercises

### Lab 0: Planning and Steering Warm-Up
- [`plan-mode-warmup/`](./plan-mode-warmup/) - Learn planning, steering, permissions, and key slash commands (15 min)

### Lab 1: Generate from Scratch
- [`java-spring-boot/`](./java-spring-boot/) - Build a complete REST API with Spring Boot

### Lab 2: Refactor Existing Code
- [`python-refactoring/`](./python-refactoring/) - Improve legacy Python code quality

### Lab 3: Frontend Development
- [`react-forms/`](./react-forms/) - Build production-ready React TypeScript forms

### Lab 4: Multi-Language Projects
- [`microservices/`](./microservices/) - Build an event-driven microservices architecture

### Lab 5: Agent Skills
- [`skills-creation/`](./skills-creation/) - Create a custom Codex skill for commit messages

### Lab 6: MCP Servers
- [`mcp-context7/`](./mcp-context7/) - Connect Codex to live library documentation via MCP

### Lab 7: Hooks
- [`hooks-guardrail/`](./hooks-guardrail/) - Block force pushes with a `PreToolUse` hook (15 min)

## Getting Started

Each exercise directory contains:
- `README.md` - Exercise instructions and Codex prompt progression
- [`starter/`](./starter/) - Initial code to work with (most exercises)
- `AGENTS.md` - Project context for Codex (most exercises)

Note: These are hands-on exercises where you build the solution using Codex. Reference implementations are not provided—the goal is to practice using Codex to generate and refactor code.

## Recommended Order

In class (about two hours of the five-hour workshop):

1. **Lab 0** - Planning and Steering Warm-Up (interaction model, 15-20 min)
2. **Lab 2** - Python Refactoring (code improvement, 45-60 min)
3. **Lab 5** - Skills Creation (extending Codex, 30 min)
4. **Lab 7** - Hooks Guardrail (lifecycle hooks, 15-20 min)
5. **Lab 6** - MCP Servers (connecting external data sources, 15-20 min)

Take-home practice:

- **Lab 1** - Java Spring Boot (generation, 60-90 min)
- **Lab 3** - React Forms (frontend development, 45-60 min)
- **Lab 4** - Microservices (multi-language, advanced, 90-120 min)

## Using Codex for Exercises

### Basic Workflow

```bash
# Navigate to exercise directory
cd java-spring-boot

# Review the AGENTS.md file
cat AGENTS.md

# Start Codex
codex

# Follow exercise instructions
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
