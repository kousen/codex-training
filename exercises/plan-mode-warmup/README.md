# Lab 1: Planning, Steering, and Permissions Warm-Up

## Objective

Get comfortable with the Codex interaction loop before the larger coding labs.
You will ask Codex to plan before editing, steer an in-flight task, inspect
permissions, and verify the resulting code.

**Time:** 15-20 minutes

## Setup

```bash
cd exercises/plan-mode-warmup/starter
```

Set up Python and pytest before class (on Windows PowerShell, use `python` instead of `python3`):

```bash
python3 --version   # 3.11+
python3 -m venv venv
source venv/bin/activate  # Windows PowerShell: .\venv\Scripts\Activate.ps1
python -m pip install pytest
```

## Part 1: Establish the Baseline and Ask for a Plan (5 minutes)

Run the existing tests first. All four should pass.

```bash
python -m pytest -q
```

Now check two cases outside that suite.

```bash
python -c "
from inventory import remove_item, apply_discount, add_item
inv = {}
add_item(inv, 'Widget', 10, 100.0)

try:
    remove_item(inv, 'NonExistent')
    print('remove_item: FIXED')
except KeyError:
    print('remove_item: STILL BROKEN')

apply_discount(inv, 'Widget', 50)
expected = 50.0
actual = inv['Widget']['price']
print(f'apply_discount: price={actual} expected={expected} result={actual == expected}')
"
```

On the starter, removing a missing item raises `KeyError` and a 50% discount on
$100 produces −$4,900. What did four passing tests actually establish?

Start Codex in this directory.

```bash
codex
```

Paste this prompt:

```text
Fix the bugs in inventory.py. Make a brief plan first, then wait for
my approval before editing. The remove_item function crashes when the
item doesn't exist, and apply_discount treats the percent parameter
incorrectly.
```

Before approving the plan, check:

- Does it address both bugs?
- Does it clarify ambiguous behavior (for example, what `remove_item` returns when an item is missing, or how `apply_discount` handles out-of-range percentages)?
- Does it mention the right files?
- Does it include verification?
- Is the scope small enough for this lab?

Leave the plan open here. In class, pause for the discussion of permissions and diffs.

## Part 2: Approve the Plan and Verify the Fix

Allow 10–15 minutes for Parts 2–5 together. Use `/permissions` to inspect the
sandbox and approval settings. Correct or approve the plan, then repeat the two
checks from Part 1 in your shell. Removing the missing item should succeed and
the discounted price should be $50. Use `/diff` to inspect how Codex got there.

## Part 3: Steer a Running Task

Ask Codex for a larger follow-up:

```text
Add regression tests to test_inventory.py for both bugs we just fixed.
Check that removing a missing item leaves the inventory intact and
that a 50% discount on a $100 item leaves its price at $50.
```

While Codex is working, send a follow-up:

```text
Also add a test for generate_report with an empty inventory.
```

Observe how Codex incorporates the new guidance into the current task or the
next step in the conversation. (If Codex finishes adding the first two tests
before you can send the follow-up, send it as the next turn—fast models often
complete tiny edits in a few seconds.)

Run the tests:

```bash
python -m pytest -v
```

If any test fails, ask Codex to diagnose and fix the failure.

## Part 4: Inspect the Session

Try these slash commands inside Codex:

| Command | Use |
|---------|-----|
| `/status` | Inspect model, session, and usage details |
| `/permissions` | View or adjust sandbox and approval settings |
| `/diff` | Review pending file changes |
| `/model` | Inspect or switch the active model |
| `/review` | Ask Codex to review the diff before you accept it |

The exact command list can vary by Codex surface and installation. Use `/help`
as the source of truth in the live session.

## Part 5: Permissions Practice

Run `/permissions` and check the current sandbox and approval policy.

Recommended training setup:

```text
sandbox: workspace-write
approval: on-request
```

For review-only work, switch to read-only:

```bash
codex --sandbox read-only
```

For unattended automation, prefer a narrow task with conservative permissions:

```bash
codex exec "Review the uncommitted diff for bugs; do not edit files" \
  --sandbox read-only
```

`codex exec` never prompts for approval, so the sandbox is the control.

## Success Criteria

- [ ] You asked Codex to propose a plan before editing
- [ ] You approved or corrected the plan
- [ ] You steered a running task with a follow-up message
- [ ] You inspected permissions and reviewed the diff
- [ ] `pytest -v` passes
- [ ] Both bugs in `inventory.py` are fixed

## Key Takeaways

1. Ask for a plan when scope, risk, or file ownership matters.
2. Use `/diff` and `/review` before accepting changes.
3. Keep sandbox and approval settings aligned with the task.
4. Verify with tests before moving on to the next lab.
