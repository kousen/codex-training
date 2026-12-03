# JSON processor refactoring lab

Work in `starter/` with Python 3.11+ and pytest. The exercise covers
`legacy_processor.py` (`load_and_process`, `process`, and `save_results`). The
file also contains a legacy `main` that uses hardcoded `/tmp` paths.

Students establish current behavior with characterization tests before asking
for edits. Use `sample_data.json` to test which records survive filtering and
in what order, cover the loader’s empty-list result for missing files and
malformed JSON, and cover `process(..., 'transform')`. Keep existing function
signatures, parameter names, and processing modes working.

Run `python -m pytest -q` from `starter/` before and after the refactor.
Documentation, packaging, and additional quality tools are take-home extensions.

## Refactoring Rules

- Always use context managers (`with open(...)`) for file I/O.
- Never mutate caller-provided input dictionaries in `process()`.
- Avoid bare `except:` clauses; catch specific exceptions.
