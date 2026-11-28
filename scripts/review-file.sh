#!/usr/bin/env bash
set -euo pipefail

# Example script showing how to parameterize a read-only Codex review.
# For reviewing Git diffs directly, prefer `codex review --uncommitted` or
# `codex review --base main`.
#
# Usage: ./review-file.sh <file> <focus-area>
# Example: ./review-file.sh UserService.java security

FILE="${1:-}"
FOCUS="${2:-}"

if [ -z "$FILE" ] || [ -z "$FOCUS" ]; then
    echo "Usage: $0 <file> <focus-area>" >&2
    echo "Example: $0 UserService.java security" >&2
    exit 1
fi

PROMPT_FILE="$(mktemp)"
trap 'rm -f "$PROMPT_FILE"' EXIT

cat > "$PROMPT_FILE" << EOF
Review the file ${FILE} focusing on ${FOCUS}:

## Specific checks for ${FOCUS}:
- Identify any ${FOCUS}-related issues
- Check best practices for ${FOCUS}
- Suggest improvements for ${FOCUS}

## General review:
- Check for bugs and errors
- Suggest code improvements
- Rate overall code quality (1-10)

Provide specific line numbers and code examples for any issues found.
EOF

echo "Reviewing ${FILE} with focus on ${FOCUS}..."
codex exec --sandbox read-only < "$PROMPT_FILE"