#!/usr/bin/env python3
"""PreToolUse hook for Lab 4: block `git push --force`.

Codex runs this script before every shell command (`matcher: "Bash"`) and sends
one JSON object on stdin. The fields you need are:

    {"tool_name": "Bash", "tool_input": {"command": "git push --force origin main"}}

To allow the command: exit 0 and print nothing.
To block the command: print a reason to stderr and exit 2.
"""
import json
import sys


def should_block(command: str) -> bool:
    """Return True when `command` is a force push."""
    # TODO (Step 2): decide which commands to block.
    # Think about: `--force`, the short form `-f`, `--force-with-lease`,
    # and commands that only mention the words, such as
    # `echo "never git push --force"`.
    return False


def main() -> None:
    event = json.load(sys.stdin)
    command = event.get("tool_input", {}).get("command", "")
    if should_block(command):
        print("Force pushes are blocked by the Lab 4 hook.", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
