# JSON processor starter

Follow the [Lab 2 instructions](../README.md) for setup, prompts, and expected
output. Run this command here to see which records survive filtering:

```bash
python -c "from legacy_processor import load_and_process; print(load_and_process('sample_data.json', 'filter'))"
```

You will write the characterization tests in this directory before modifying
the loader. Return here for Lab 6 to add a file-based test with pytest.
