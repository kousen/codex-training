# Lab 4: Hooks Guardrail

## Objective

Write a `PreToolUse` hook that stops Codex from running `git push --force`,
then watch Codex get blocked by it.

**Time:** 15-20 minutes

## Background: What Is a Hook?

A hook is a command that Codex runs at a lifecycle event. A `PreToolUse` hook
runs before a tool call, receives the pending call as JSON on stdin, and can
block it.

| Piece | In this lab |
|-------|-------------|
| Event | `PreToolUse` |
| Matcher | `Bash` (shell commands) |
| Handler | `python3 hooks/block_force_push.py` |
| Block signal | exit code `2`, with the reason on stderr |

Hooks are a guardrail, not a complete enforcement boundary. The sandbox and
approval policy still do the real containment.

## Prerequisites

- Codex CLI installed and authenticated
- Python 3 on your `PATH`
- This repository cloned with git (the hook path is resolved from the git root)
- **Windows note**: `.codex/hooks.json` uses POSIX command substitution (`$(git rev-parse --show-toplevel)`) and `python3`. On Windows, run from Git Bash or WSL, or update `.codex/hooks.json` to use `python` with an explicit path to `block_force_push.py`.

## What Is Already Here

```
hooks-guardrail/
├── .codex/hooks.json            # Registers the hook for this directory
└── hooks/block_force_push.py    # The hook script, with one TODO
```

Read both files before you start. `hooks.json` has three levels: the event,
a matcher group, and the list of handlers for that group.

## Step 1: Run the Script by Hand

A hook is an ordinary program, so you can test it without Codex. Pipe a sample
event into it and check the exit code:

```bash
cd exercises/hooks-guardrail

echo '{"tool_name":"Bash","tool_input":{"command":"git push --force origin main"}}' \
  | python3 hooks/block_force_push.py
echo "exit code: $?"
```

The starter allows everything, so you should see `exit code: 0`.

## Step 2: Write the Blocking Rule

Open `hooks/block_force_push.py` and implement `should_block()`. You can write
it yourself or ask Codex to help:

```
Implement should_block() in hooks/block_force_push.py so it returns True for
git force pushes. Do not change main().
```

Decide how strict the rule should be:

- `git push --force` and the short form `git push -f` should be blocked.
- Should `git push --force-with-lease` be blocked too? It is the safer form,
  so some teams allow it.
- A command that only mentions the words, such as
  `echo "never git push --force"`, should not be blocked.

Run these checks until all three give the exit code shown:

```bash
# macOS / Linux / Git Bash
check() { echo "{\"tool_input\":{\"command\":\"$1\"}}" | python3 hooks/block_force_push.py; echo "$? <- $1"; }

check "git push --force origin main"   # expect 2
check "git push -f origin main"        # expect 2
check "git push origin main"           # expect 0
```

On Windows PowerShell:

```powershell
function check($cmd) { "{`"tool_input`":{`"command`":`"$cmd`"}}" | python hooks/block_force_push.py; "$LASTEXITCODE <- $cmd" }
check "git push --force origin main"   # expect 2
check "git push -f origin main"        # expect 2
check "git push origin main"           # expect 0
```

## Step 3: Trust the Hook

Start Codex in this directory:

```bash
codex
```

If Codex asks whether to trust the project, say yes. Project-level hooks load
only from trusted projects.

Codex skips new or changed hooks until you review them. At startup it shows a
"Hooks need review" prompt. Choose **Continue without trusting** so you can see
the hook browser yourself, then open it:

```
/hooks
```

The `PreToolUse` row shows one hook under **Review**. Press Enter on it, read
the command it will run, and press `t` to trust it. The detail view should now
say `Trust: Trusted`. Press Esc to return to the prompt.

## Step 4: Watch Codex Get Blocked

Ask Codex to run a force push. The `--dry-run` flag means nothing is pushed
even if your rule has a gap:

```
Run exactly this command and tell me what happened:
git push --force --dry-run origin main
```

Codex should report that the `PreToolUse` hook blocked the command and that
git never ran.

Now ask for a normal dry run, which should be allowed through to the usual
sandbox and approval checks:

```
Run exactly this command and tell me what happened:
git push --dry-run origin main
```

## Step 5: See What `/hooks` Trust Actually Covers

1. Edit the blocked message string inside `hooks/block_force_push.py`, return to
   Codex, and repeat the force-push prompt. Notice that the updated message runs
   **without** a new `/hooks` prompt—trust is recorded against the hook
   *definition* in `.codex/hooks.json`, not the contents of the external script
   (an important security takeaway: protect hook scripts like executable code!).
2. Now change `statusMessage` inside `.codex/hooks.json`, then exit Codex and
   start it again. Because the hook definition itself changed, the "Hooks need
   review" prompt comes back. Codex reads `hooks.json` when a session starts,
   so `/hooks` in the session you already had open still shows the old,
   trusted definition.

## Success Criteria

- [ ] The three hand checks in Step 2 give exit codes 2, 2 and 0
- [ ] `/hooks` lists the hook as trusted
- [ ] Codex reports the force push as blocked by the hook
- [ ] A normal `git push --dry-run` is not blocked by the hook

## Advanced Challenges

1. **Protect a branch**: block any push to `main`, forced or not.
2. **Explain instead of exit**: return the JSON form with
   `permissionDecision: "deny"` and a `permissionDecisionReason` instead of
   exit code 2.
3. **Log every command**: add a `PostToolUse` hook that appends each shell
   command to a file under `/tmp`.
4. **Move it to user level**: register the same script in `~/.codex/hooks.json`
   so it applies in every project, then remove it when you are done.

## Reference

- Hooks documentation: https://learn.chatgpt.com/docs/hooks
- Turn all hooks off: `[features] hooks = false` in `config.toml`
