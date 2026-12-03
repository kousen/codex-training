#!/usr/bin/env python3
"""PreToolUse hook for Lab 4: block `git push --force`.

Codex runs this script before every shell command (`matcher: "Bash"`) and sends
one JSON object on stdin. The fields you need are:

    {"tool_name": "Bash", "tool_input": {"command": "git push --force origin main"}}

To allow the command: exit 0 and print nothing.
To block the command: print a reason to stderr and exit 2.
"""
import json
import shlex
import sys


def should_block(command: str) -> bool:
    """Return True when `command` is a force push."""
    # shortcut: recognize direct git push commands, use a shell parser for compound commands.
    try:
        args = shlex.split(command, comments=True)
    except ValueError:
        return False
    if args[:2] != ["git", "push"]:
        return False
    for arg in args[2:]:
        if arg == "--":
            break
        if arg in {"-f", "--force", "--force-with-lease"} or arg.startswith("--force-with-lease="):
            return True
    return False


def main() -> None:
    event = json.load(sys.stdin)
    command = event.get("tool_input", {}).get("command", "")
    if should_block(command):
        print("Force pushes are blocked by the Lab 4 hook.", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
