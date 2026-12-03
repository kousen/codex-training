# JSON processor starter

Follow the [Lab 2 instructions](../README.md) for setup, prompts, and expected
output. Run this command here to see which records survive filtering:

```bash
python -c "from legacy_processor import load_and_process; print(load_and_process('sample_data.json', 'filter'))"
```

You will write the characterization tests in this directory before modifying
the processor. Return here for **Lab 5** to add a file-based test with pytest
and Context7.

For the optional type-checking extension, run these commands from this
directory with the lab virtual environment active:

```bash
python -m pip install mypy
python -m mypy
python -m pytest -q
```

The mypy configuration checks `legacy_processor.py` in strict mode.
