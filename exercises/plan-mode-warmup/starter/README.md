# Inventory module

This Python 3.11+ module is the code for the [planning and verification lab](../README.md).
Start with the lab guide for environment setup and the workshop sequence.

## Working with inventory

An inventory is a dictionary keyed by item name. Each entry holds a quantity and a
unit price. Adding an existing name replaces its entry. Use `restock` to increase
its quantity while keeping its price.

Run this example in a Python session from this directory.

```python
from inventory import add_item, find_low_stock, get_total_value, restock

stock = {}
add_item(stock, "Widget", quantity=2, price=5.00)
assert find_low_stock(stock, threshold=3) == ["Widget"]
restock(stock, "Widget", amount=1)
assert find_low_stock(stock, threshold=3) == []
assert get_total_value(stock) == 15.00
```

`generate_report(stock)` returns a printable string with one row per item,
sorted by name, and a total inventory value. The lab explores two other
operations, `remove_item` and `apply_discount`.

## Running the tests

With the lab environment active, run `python -m pytest -q` from this directory.
The [exercise conventions](../AGENTS.md) require at least 80% test coverage on new code.
