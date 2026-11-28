# Lab 5: MCP Servers with Context7

## Objective

Configure an MCP (Model Context Protocol) server in Codex and use it to pull
current library documentation into your prompts.

**Time:** 15-20 minutes

## Background: What Is MCP?

MCP is a protocol that lets Codex connect to external tools, data sources, and
documentation servers. Instead of relying only on model knowledge, Codex can
call MCP tools during a conversation.

Context7 is a documentation MCP server. It commonly exposes tools like:

| Tool | Purpose |
|------|---------|
| `resolve-library-id` | Converts a library name, such as `pytest`, to a Context7 library ID |
| `query-docs` | Fetches current documentation and code examples for that library |

## Prerequisites

- Codex CLI installed and authenticated
- Node.js 20.18.1+ with `npx` available
- Internet access

Most Context7 setups work without an API key. If your Context7 account or
environment requires authentication, follow the Context7 dashboard instructions
and put secrets in environment variables, not directly in `config.toml`.

## Step 1: Add Context7 to Codex

```bash
codex mcp add context7 -- npx -y @upstash/context7-mcp
```

Verify the server is configured:

```bash
codex mcp list
```

From the training repository root, open a new session in your Lab 2 workspace:

```bash
cd exercises/python-refactoring/starter
source venv/bin/activate  # Windows PowerShell: .\venv\Scripts\Activate.ps1
codex
```

Inspect the live session:

```text
/mcp
```

## What Just Happened?

The CLI added a block like this to `~/.codex/config.toml`:

```toml
[mcp_servers.context7]
command = "npx"
args = ["-y", "@upstash/context7-mcp"]
```

When Codex starts, it launches the server as a subprocess, discovers the tools,
and can call those tools when your prompt asks for current docs.

## Step 2: Find the pytest documentation

```text
Use Context7 to resolve pytest and look up its tmp_path fixture.
Show the documentation source. What does each test receive, and
how does the example write a file inside it?
```

Watch for the library lookup and the documentation query. Open the source and
identify the line that writes a file relative to the temporary directory.

## Step 3: Apply it to the Lab 2 loader

```text
Using that documentation, add one pytest test for load_and_process.
Use tmp_path to write a new, valid JSON file with one inactive record
followed by one active record. Assert that filter mode returns only the
active record with its fields intact. Leave the implementation unchanged.
```

Run `python -m pytest -q` with the environment from Lab 2. Inspect the diff and
identify what the temporary file lets you vary independently of the shared
sample. You can also do this step with the original loader in a fresh checkout.

## Step 4: Contrast with a Fast-Moving API (3 minutes)

Take-home Lab 7 uses Zod v4. Try this code-review question in the same session:

```text
A teammate used z.string().email() in a new registration form. Use Context7
to check the Zod v4 documentation. Would you keep that expression in new
code? Show the source for your recommendation.
```

Open the cited source. What does it say about whether the existing expression
still works? Which expression does it recommend for new code?

## Configuration Options

### User-Level Config

`codex mcp add` writes user-level MCP config by default:

```toml
[mcp_servers.context7]
command = "npx"
args = ["-y", "@upstash/context7-mcp"]
startup_timeout_sec = 20
tool_timeout_sec = 60
```

### Project-Level Config

For a project-specific MCP server, create `.codex/config.toml` in a trusted
project:

```toml
[mcp_servers.context7]
command = "npx"
args = ["-y", "@upstash/context7-mcp"]
startup_timeout_sec = 20
tool_timeout_sec = 60
```

Project-level config is useful when a server exposes data specific to one
codebase, such as a local database schema or internal docs.

### Remote HTTP Servers

Some MCP servers use HTTP instead of a local process:

```toml
[mcp_servers.context7_remote]
url = "https://mcp.context7.com/mcp"
startup_timeout_sec = 20
tool_timeout_sec = 60
```

If a bearer token is required:

```toml
[mcp_servers.example_remote]
url = "https://example.com/mcp"
bearer_token_env_var = "EXAMPLE_MCP_TOKEN"
```

OAuth-capable MCP servers can be authenticated with:

```bash
codex mcp login server-name
```

## Optional: Add OpenAI Docs MCP

```bash
codex mcp add openaiDeveloperDocs --url https://developers.openai.com/mcp
```

Use it when working with Codex, the OpenAI API, ChatGPT Apps SDK, or other
OpenAI developer products.

## Success Criteria

- [ ] `context7` appears in `codex mcp list`
- [ ] `/mcp` shows the server in an interactive session
- [ ] Codex can resolve a library name to a Context7 ID
- [ ] Codex can fetch documentation before generating code
- [ ] Your file-based loader test passes and you can point to the pytest documentation you used
- [ ] You can justify your email-validation choice from the Zod v4 documentation

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Server fails to start | Check that `npx` is on your `PATH` and Node.js 20.18.1+ is installed |
| Tools do not appear | Restart Codex after adding the server |
| Tool call times out | Check network access and increase `tool_timeout_sec` |
| Auth fails | Use environment variables or `codex mcp login` for supported servers |

## Advanced Challenges

1. Add a second MCP server, such as GitHub or PostgreSQL.
2. Add a project-scoped MCP config for one exercise.
3. Add an `AGENTS.md` note telling Codex when to use current docs before coding.
