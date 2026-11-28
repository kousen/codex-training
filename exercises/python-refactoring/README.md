# Lab 2: Refactor a JSON Loader

**45–60 minutes.** Use a characterization test to record what a legacy function
does today. Then ask Codex to improve how it opens and reads a file. The same
test must pass before and after the edit.

## 1. Run the starter (10 minutes)

From the repository root, run:

```bash
cd exercises/python-refactoring/starter
python -m venv venv
source venv/bin/activate  # Windows PowerShell: .\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -c "from legacy_processor import load_and_process; print(load_and_process('sample_data.json', 'filter'))"
```

Open `sample_data.json` and compare the three inputs to the output. You should
get Ada (ID 1) and Lin (ID 3), in that order, with their original fields.
Grace is inactive. This command exercises the loader directly. The module’s
legacy `main()` expects a separate file under `/tmp`.

## 2. Capture the current behavior (10–15 minutes)

Start `codex` in `starter/`. Ask:

```text
Read the lab AGENTS.md, legacy_processor.py, and sample_data.json.
Write pytest tests for load_and_process. Assert the two full records
returned by filter, in order. Also capture what the loader returns
for a missing file and malformed JSON. Only edit the tests in this step.
```

Run `python -m pytest -q`. Read the assertions before continuing. Both error
cases currently return an empty list. Would a test that checked only the
number of records catch an accidental change to a name or the output order?

## 3. Refactor the loader (15–20 minutes)

```text
Refactor load_and_process so the file closes even if JSON parsing fails.
Keep the function signature and its existing results. Leave the processing
modes and other functions alone. Explain the scope of the change first.
```

Run the same tests. Inspect `/diff` and check the exception path as well as
the normal path. If Codex changes a test to make the refactor pass, ask it to
explain the behavior change and restore the original assertion.

## 4. Review with a partner (10–15 minutes)

Show the input, the test that captures the output, and the change that closes
the file on error. Name one behavior you preserved that you might choose to
change in a separate task. Keep this directory for the Context7 lab.

## Take-home extensions

Choose one goal for a separate change: add type checking to the processor,
document its public functions with Sphinx, or package it with a
`pyproject.toml`. Decide how you will verify that change before asking Codex
to implement it.
