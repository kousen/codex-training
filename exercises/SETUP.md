# Exercise Setup Instructions

## Overview

This directory contains hands-on exercises for learning OpenAI Codex. Each exercise is designed to teach different aspects of using Codex for real-world development tasks.

## Exercise Structure

```
exercises/
├── plan-mode-warmup/      # Lab 1: Planning, steering, and permissions (in class)
├── python-refactoring/    # Lab 2: Legacy code refactoring (in class)
├── skills-creation/       # Lab 3: Custom Codex skills (in class)
├── hooks-guardrail/       # Lab 4: PreToolUse hook blocking force pushes (in class)
├── mcp-context7/          # Lab 5: Current docs through MCP (in class)
├── java-spring-boot/      # Lab 6: REST API development (take-home)
├── react-forms/           # Lab 7: Frontend development (take-home)
└── microservices/         # Lab 8: Distributed systems (take-home)
```

## Prerequisites

### In class

Bring Git, an authenticated Codex CLI, Python 3.11+ with pytest, and Node.js
20.18.1+ with npm and npx for Context7. Lab 5 needs internet access. (On
Windows PowerShell, use `python` instead of `python3`.)

```bash
codex --version
python3 --version
node --version
npx --version
```

### Take-home

Lab 6 uses Java 17+ and Maven. For Lab 7's React starter use Node 22.13+ on the
22.x line or a current 24.x LTS release. Lab 8 also uses Go, Docker, and Docker
Compose. Start the following setup blocks from the `exercises/` directory.

## Setup Instructions

### Lab 1: Planning and Steering Warm-Up (In Class)

```bash
cd plan-mode-warmup/starter
python3 -m venv venv
source venv/bin/activate  # Windows PowerShell: .\venv\Scripts\Activate.ps1
python -m pip install pytest
```

The starter includes:
- `inventory.py` — Small Python module with two intentional bugs
- `test_inventory.py` — Partial test suite

**Your Task**: Practice planning, steering, permissions, and key slash commands while fixing bugs and adding tests.

### Lab 2: Python Refactoring (In Class)

```bash
cd python-refactoring/starter
python3 -m venv venv
source venv/bin/activate  # Windows PowerShell: .\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

The starter includes:
- `legacy_processor.py` - Poorly written code that needs refactoring
- `sample_data.json` - Two active records and one inactive record
- `requirements.txt` - pytest for the classroom checks

**Your Task**: Add a rule to `AGENTS.md`, capture current behavior with pytest, refactor file handling and input mutation, and rerun the same tests.

### Lab 3: Skills Creation (In Class)

```bash
cd skills-creation
```

This lab teaches you to create custom Codex skills. No starter code is needed—you'll use the built-in `$skill-creator` skill to bootstrap your own skill.

**Your Task**: Create a custom skill that generates conventional commit messages.

### Labs 4 and 5 (In Class)

Open the [hooks lab](hooks-guardrail/README.md) (Lab 4) for the hook smoke test
and dry run. For the [Context7 lab](mcp-context7/README.md) (Lab 5), return to
the Lab 2 starter directory and reactivate its Python environment.

### Lab 6: Spring Boot API (Take-Home)

```bash
cd java-spring-boot/starter
mvn clean install
```

The starter project includes:
- Basic Spring Boot application structure
- Maven configuration with all dependencies (including JaCoCo)
- Empty main class and `application.yml` ready for implementation

**Your Task**: Use Codex to build a complete task management API.

### Lab 7: React TypeScript Forms (Take-Home)

```bash
cd react-forms/starter
npm ci
npm run type-check
npm run dev
```

The starter includes:
- Vite + React + TypeScript setup with its own starter `AGENTS.md`
- Vitest for the tests you write during the lab
- Basic App component with placeholder
- Core dependencies (ESLint, Tailwind, and coverage are added during the lab steps)

**Your Task**: Use Codex to build a production-ready registration form.

### Lab 8: Microservices Architecture (Take-Home)

```bash
cd microservices

# Start infrastructure services
docker compose up -d

# Install dependencies for each service
cd auth-service && npm install && cd ..
cd order-service && pip install -r requirements.txt && cd ..
cd notification-service && go mod download && go test ./... && cd ..
cd analytics-service && mvn test && cd ..
```

The starter includes:
- Docker Compose configuration for RabbitMQ, PostgreSQL, MongoDB, Redis
- Skeleton directories for `auth-service`, `order-service`, `notification-service`, and `analytics-service`

**Your Task**: Use Codex to implement a complete microservices system.

## Using Codex for Exercises

### Best Practices

1. **Start with AGENTS.md**: Each exercise has an AGENTS.md file that provides context to Codex
2. **Use appropriate sandbox mode**: Start with `workspace-write` and `on-request`
3. **Review generated code**: Never blindly accept AI suggestions
4. **Test frequently**: Run tests after each major change
5. **Commit often**: Use Git to track your progress
6. **Use MCP docs when APIs matter**: Ask Codex to look up current docs before using fast-moving libraries

### Example Workflow

```bash
# Navigate to exercise
cd java-spring-boot/starter

# Start Codex
codex

# Follow the prompts in README.md
"Generate a Spring Boot REST API for task management with full CRUD operations"

# Review the generated code
# Test the implementation
mvn test

# Iterate and improve
"Add input validation and error handling to all endpoints"
```

## Common Commands

### Spring Boot
```bash
# Run application
mvn spring-boot:run

# Run tests
mvn test

# Build
mvn clean package
```

### Python
```bash
# Run tests
pytest

# Check coverage
pytest --cov=src --cov-report=html

# Format code
black .
isort .

# Type check
mypy .
```

### React
```bash
# Development server
npm run dev

# Run tests
npm test

# Build for production
npm run build

# Type check
npm run type-check
```

### Microservices
```bash
# Start all infrastructure
docker compose up -d

# View logs
docker compose logs -f

# Stop all services
docker compose down
```

## Troubleshooting

### Port Conflicts
If you get port already in use errors:
- Spring Boot: Change port in `application.yml`
- React: Change port in `vite.config.mts`
- Microservices: Update ports in `docker-compose.yml`

### Database Connection Issues
- Ensure Docker is running
- Check if containers are healthy: `docker ps`
- View logs: `docker compose logs postgres`

### Package Installation Problems
- Clear npm cache: `npm cache clean --force`
- Delete node_modules and reinstall: `rm -rf node_modules && npm install`
- For Python, recreate virtual environment

## Getting Help

1. Check the exercise README.md for specific instructions
2. Review the AGENTS.md file for context
3. Use Codex in Ask mode: `codex "Explain the error I'm getting"`
4. Refer to the main slides for concept explanations

## Success Tips

- Read the entire exercise README before starting
- Use Codex's session resumption if you need to take breaks
- Experiment with different prompts to get better results
- Don't hesitate to refine and iterate on generated code
- Compare your solution with others in the discussion forum
