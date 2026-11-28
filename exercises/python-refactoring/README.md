# Lab 2: Refactor a Legacy JSON Processor

**30–40 minutes.** Practice using `AGENTS.md` to steer Codex, write
characterization tests to lock down current behavior, and refactor a legacy
module safely while keeping the same tests green.

## 1. Run the starter (5 minutes)

From the repository root, run (on Windows PowerShell, use `python` instead of `python3`):

```bash
cd exercises/python-refactoring/starter
python3 -m venv venv
source venv/bin/activate  # Windows PowerShell: .\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -c "from legacy_processor import load_and_process; print(load_and_process('sample_data.json', 'filter'))"
```

Open `sample_data.json` and `legacy_processor.py`. Compare the three input
records to the output: you should get Ada (ID 1) and Lin (ID 3), in that order,
with their original fields (Grace is inactive). Notice three classic legacy
smells in `legacy_processor.py`:

- `load_and_process` and `save_results` call `open()`/`close()` manually (leaking handles on exceptions).
- `load_and_process` uses a bare `except:` that swallows every error silently.
- `process(..., 'transform')` mutates the caller's input dictionaries in place.

(The module’s legacy `main()` expects a separate file under `/tmp`; we exercise
the library functions directly.)

## 2. Update AGENTS.md and capture current behavior (8–10 minutes)

Open `exercises/python-refactoring/AGENTS.md` (one level up from `starter/`).
Add these project conventions under a `## Refactoring Rules` heading:

```markdown
## Refactoring Rules
- Always use context managers (`with open(...)`) for file I/O.
- Never mutate caller-provided input dictionaries in `process()`.
- Avoid bare `except:` clauses; catch specific exceptions.
```

Now start `codex` in `starter/` (Codex walks upward and loads the updated
`AGENTS.md` automatically). Ask:

```text
Read the lab AGENTS.md, legacy_processor.py, and sample_data.json.
Write pytest characterization tests for load_and_process and process:
1. Assert the two full records returned by load_and_process(..., 'filter'), in order.
2. Capture what load_and_process returns for a missing file and for malformed JSON.
3. Capture what process(..., 'transform') returns for a sample list of dicts.
Only edit the tests in this step.
```

Run `python -m pytest -q`. Read the assertions before continuing. Both error
cases currently return an empty list. Would a test that checked only the
number of records catch an accidental change to a name or the output order?

## 3. Refactor safely and verify the diff (12–15 minutes)

Now ask Codex to apply the rules you put in `AGENTS.md`:

```text
Refactor the processor according to the lab’s AGENTS.md. Before editing,
tell me which rules could change behavior that a caller can observe.
Wait for my approval.
```

Compare Codex’s plan with the rules you wrote. Decide which errors should
still return an empty list. Then approve the plan and run `python -m pytest -q`
with the same characterization tests.

Add a separate test for the intentional behavior change. Save a copy of a
record, call `process(records, 'transform')`, then check both the original
record and the returned fields. Why could the earlier output test pass with
either implementation? Use `/diff` to point to the change that explains it.

## 4. Review with a partner (5–10 minutes)

Show the rule you added to `AGENTS.md`, the characterization tests, and `/diff`.
Name one legacy behavior you preserved (such as returning `[]` on malformed JSON)
that you might choose to change in a separate, explicit task. Keep this
directory for **Lab 5** (Context7).

## Take-home extensions

Choose one goal for a separate change: add type annotations and `mypy` checking,
document public functions with Sphinx, or package the module with a
`pyproject.toml`. Decide how you will verify that change before asking Codex
to implement it.
