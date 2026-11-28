# JSON processor refactoring lab

Work in `starter/` with Python 3.11+ and pytest. The exercise covers
`load_and_process` in `legacy_processor.py`. The file also contains
`process`, `save_results`, and a legacy `main` that uses hardcoded paths.

Students establish the behavior before asking for edits. Use
`sample_data.json` to test which records survive filtering and in what order.
Cover the loader’s empty-list result for a missing file and malformed JSON.
Keep existing function signatures, keyword arguments, and processing modes
working. Limit the in-class refactor to the loader and its tests.

Run `python -m pytest -q` from `starter/` before and after the refactor.
Documentation, packaging, and additional quality tools are take-home extensions.
