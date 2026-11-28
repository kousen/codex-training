# OpenAI Codex Training

A hands-on training course for using OpenAI Codex across the CLI, app, IDE extensions, and cloud workflows.

## Course Overview

This 5-hour hands-on workshop covers installation, authentication, safe agent workflows, configuration, MCP servers, skills, cloud tasks, and practical development labs.

### What You'll Learn

- 🚀 **Installation & Setup**: CLI, app, IDE, ChatGPT login, and API-key authentication
- 🛡️ **Safety & Security**: Sandbox modes, approval policies, trusted projects, and reviews
- 🎯 **Core Features**: AGENTS.md guidance, skills, hooks, profiles, and session resumption
- ⚡ **Agent Skills**: Reusable workflow bundles with scripts, references, and assets
- 🔧 **Advanced Capabilities**: MCP integration, Codex Cloud, local OSS models, and CI/CD workflows
- 💻 **Practical Skills**: Real-world exercises in Java, Python, and TypeScript

## Prerequisites

- Command-line experience
- Basic programming knowledge in at least one language
- Git familiarity
- Docker (for advanced exercises)

## Repository Structure

```
codex-training/
├── slides.md                     # Slidev presentation (about 130 slides)
├── exercises/                    # Hands-on labs with starter code
│   ├── plan-mode-warmup/        # Lab 1: Plan mode and steering warm-up (in class)
│   ├── python-refactoring/      # Lab 2: Legacy code refactoring (in class)
│   ├── skills-creation/         # Lab 3: Create custom Codex skills (in class)
│   ├── hooks-guardrail/         # Lab 4: Block force pushes with a PreToolUse hook (in class)
│   ├── mcp-context7/            # Lab 5: Connect current docs through MCP (in class)
│   ├── java-spring-boot/        # Lab 6: Spring Boot REST API (take-home)
│   ├── react-forms/             # Lab 7: React TypeScript forms (take-home)
│   └── microservices/           # Lab 8: Multi-language microservices (take-home)
├── config-examples/              # Sample configurations
│   ├── basic-config.toml        # Minimal setup for beginners
│   └── advanced-config.toml     # Full features with MCP, profiles
├── prompts/                      # Custom prompt templates (deprecated; migrate to skills)
│   └── *.md                     # security-audit, test-gen, etc.
├── docs/                         # Reference documentation
│   ├── TROUBLESHOOTING.md       # Common issues and solutions
│   └── MODEL-SELECTION.md       # Cost/performance guide
├── .github/workflows/            # CI/CD examples
│   └── codex-review.yml         # Automated PR review with Codex
└── exports/                      # Slide exports (PDF)
```

## Quick Start

### 1. Install Codex

```bash
# Official install script (macOS/Linux)
curl -fsSL https://chatgpt.com/codex/install.sh | sh

# Via npm
npm install -g @openai/codex

# Via Homebrew (macOS/Linux)
brew install --cask codex

# Verify installation
codex --version
```

### 2. Authenticate

```bash
# ChatGPT account (recommended)
codex login

# Or store an API key with Codex
printenv OPENAI_API_KEY | codex login --with-api-key
```

### 3. Run Your First Command

```bash
codex "Create a hello world function in Python"
```

### 4. Start the Training

```bash
# Clone this repository
git clone https://github.com/kousen/codex-training
cd codex-training

# Install dependencies for slides
npm install

# Start the presentation
npm run dev

# Open browser to http://localhost:3030
```

## Slides Online

Every push to `main` that touches `slides.md` rebuilds the deck twice, via the workflows in [`.github/workflows/`](.github/workflows/):

- **Web version** (GitHub Pages): **<https://kousen.github.io/codex-training/>**
- **PDF**: [`codex-training-slides.pdf`](https://github.com/kousen/codex-training/releases/latest/download/codex-training-slides.pdf) from the rolling `slides-latest` release

## Exercises

The five-hour workshop runs **Labs 1–5** in class (about 2 hours of lab time). Start Lab 1 immediately after “Starting Codex” and return to the plan after the permissions discussion. The web search, image input, cloud, enterprise policy, and troubleshooting slides are available for Q&A. **Labs 6–8** are take-home practice.

### Lab 1: Planning and Steering Warm-Up (In Class)
Learn the current Codex interaction model before the larger labs:
- Ask Codex to propose a plan before editing
- Steer an in-flight task with follow-up messages
- Inspect permissions, model choice, and diffs with slash commands

**Time**: 15–20 minutes

### Lab 2: Python Code Refactoring (In Class)
Refactor the legacy JSON processor in `python-refactoring/starter/`:

- Add a project rule to `AGENTS.md` and run the supplied JSON fixture
- Capture current behavior in pytest before editing
- Refactor file handling, exception handling, and in-place dict mutation while keeping tests green

**Time**: 30–40 minutes

### Lab 3: Skills Creation (In Class)
Create a custom Codex skill using `$skill-creator`:
- SKILL.md format with YAML frontmatter
- Conventional commit message generator
- Team sharing via repository

**Time**: 25–30 minutes

### Lab 4: Hooks Guardrail (In Class)
Write a `PreToolUse` hook that blocks `git push --force`:
- Test the hook script by hand with a sample event
- Review and trust the hook with `/hooks`
- Watch Codex get blocked, then verify what `/hooks` trust actually tracks

**Time**: 15–20 minutes

### Lab 5: MCP Servers with Context7 (In Class)
Connect Codex to current library documentation:
- Add Context7 as an MCP server
- Inspect configured MCP tools
- Use Context7 to look up pytest `tmp_path` for the Lab 2 loader and contrast with Zod v4 live docs

**Time**: 15–20 minutes

### Lab 6: Spring Boot REST API (Take-Home)
Build a complete task management API with Spring Boot, including:
- CRUD operations with validation
- H2 database integration
- OpenAPI documentation
- Comprehensive test suite

**Time**: 60–90 minutes

### Lab 7: React TypeScript Forms (Take-Home)
Create a production-ready registration form with:
- React Hook Form + Zod v4 validation
- Accessibility compliance
- Multi-step workflow
- Full test coverage

**Time**: 45–60 minutes

### Lab 8: Microservices Architecture (Take-Home)
Build an event-driven microservices system with:
- Multiple languages (Node.js, Python, Go, Java)
- RabbitMQ message queue
- Docker orchestration
- API gateway

**Time**: 90–120 minutes

## Key Codex Features Covered

### Core Features
- ✅ Terminal UI navigation
- ✅ Sandbox modes and approval policies
- ✅ Project memory with AGENTS.md
- ✅ Profiles, skills, and hooks
- ✅ Session management and resumption

### Agent Skills
- ✅ Creating reusable skill bundles
- ✅ SKILL.md format and structure
- ✅ Explicit (`$skill-name`) and implicit invocation
- ✅ Built-in skills: `$skill-creator`, `$skill-installer`
- ✅ Skills vs prompts comparison

### Advanced Features
- ✅ Model Context Protocol (MCP)
- ✅ OpenAI models plus local OSS providers through Ollama or LM Studio
- ✅ Headless integration from other tools (`codex exec` / `codex review`)
- ✅ Codex App, IDE extensions, and Codex Cloud workflows
- ✅ CI/CD integration
- ✅ Non-interactive execution

### Configuration
- ✅ TOML configuration files
- ✅ Project-local config (`.codex/config.toml`)
- ✅ Environment variables
- ✅ Shell environment policies
- ✅ Notification systems

## Tips for Success

1. **Start Conservatively**: Use `workspace-write` with `on-request`, or `read-only` for review-only tasks
2. **Use AGENTS.md**: Provide context for better results
3. **Create Profiles**: Separate development/production configurations
4. **Review Generated Code**: Never blindly accept AI suggestions
5. **Leverage MCP**: Pull current documentation and project data into prompts
6. **Test Thoroughly**: Always verify generated code works correctly

## Useful Commands Reference

```bash
# Basic usage
codex                          # Interactive mode
codex "prompt"                 # Start with initial prompt
codex exec "prompt"            # Execute and exit
codex resume                   # Resume session picker
codex resume --last            # Resume most recent session
codex update                   # Update the CLI

# Configuration
codex --profile development    # Use specific profile
codex --sandbox read-only      # Set sandbox mode
codex --model <name>           # Pin a model (/model or codex debug models lists your catalog)
codex --strict-config          # Fail fast on stale/unknown config keys
codex --search "latest docs"   # Enable live web search for that run

# Advanced
codex mcp list                 # List configured MCP servers
codex mcp login server-name    # OAuth login for supported MCP servers
codex doctor                   # Diagnose install, config, auth, and runtime health
codex cloud exec --env "$ENV_ID" "prompt"      # Launch a cloud task
codex cloud diff <task-id>     # Inspect cloud task changes
codex cloud apply <task-id>    # Apply cloud task changes locally
codex login --device-auth      # Device-auth flow for remote/headless environments
codex review --uncommitted     # Review local changes
codex review --base main       # Review your branch against main
```

Inside an interactive Codex session, you can also invoke skills directly:

```text
$skill-creator
$skill-installer linear
$create-plan
```

## Resources

### Course Materials
- [Course Slides](./slides.md) - Full Slidev presentation
- [Exercises](./exercises/) - Hands-on labs with starter code
- [Troubleshooting Guide](./docs/TROUBLESHOOTING.md) - Common issues and solutions
- [Model Selection Guide](./docs/MODEL-SELECTION.md) - Cost/performance optimization

### Official Documentation
- [Codex CLI Documentation](https://learn.chatgpt.com/docs/codex/cli)
- [Codex App Documentation](https://learn.chatgpt.com/docs/app)
- [Codex MCP Documentation](https://learn.chatgpt.com/docs/extend/mcp)
- [Codex GitHub Repository](https://github.com/openai/codex)
- [Agent Skills Documentation](https://learn.chatgpt.com/docs/build-skills)
- [Skills Catalog](https://github.com/openai/skills)
- [Model Context Protocol](https://modelcontextprotocol.io)
- [agentskills.io Specification](https://agentskills.io)

## Instructor

**Kenneth Kousen**
- President, Kousen IT, Inc.
- Author & Technical Trainer
- ken.kousen@kousenit.com
- https://www.kousenit.com

## Contributing

Found an issue or want to contribute? Please:
1. Open an issue on GitHub
2. Submit a pull request
3. Share your experience

## License

This training material is licensed under the MIT License. See [LICENSE](./LICENSE) file for details.

## Acknowledgments

- OpenAI for Codex
- The open-source community for MCP tools

---

**Ready to start?** Navigate to the [exercises](./exercises/) directory and begin with Lab 1!
