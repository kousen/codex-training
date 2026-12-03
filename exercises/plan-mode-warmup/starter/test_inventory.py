"""Tests for the inventory module."""
from inventory import (
    add_item,
    apply_discount,
    find_low_stock,
    generate_report,
    get_total_value,
    remove_item,
)


def test_add_item():
    inv = {}
    add_item(inv, "Widget", 10, 2.50)
    assert "Widget" in inv
    assert inv["Widget"]["quantity"] == 10


def test_total_value():
    inv = {}
    add_item(inv, "Widget", 10, 2.50)
    add_item(inv, "Gadget", 5, 10.00)
    assert get_total_value(inv) == 75.00


def test_removing_an_item_twice_preserves_other_items():
    inv = {}
    add_item(inv, "Widget", 10, 2.50)
    add_item(inv, "Gadget", 5, 10.00)

    assert remove_item(inv, "Widget") is None
    assert remove_item(inv, "Widget") is None
    assert inv == {"Gadget": {"quantity": 5, "price": 10.00}}


def test_apply_percentage_discount():
    inv = {}
    add_item(inv, "Widget", 10, 100.00)

    apply_discount(inv, "Widget", 50)

    assert inv["Widget"]["price"] == 50.00
    assert inv["Widget"]["quantity"] == 10


def test_find_low_stock():
    inv = {}
    add_item(inv, "Widget", 3, 2.50)
    add_item(inv, "Gadget", 50, 10.00)
    low = find_low_stock(inv, 5)
    assert "Widget" in low
    assert "Gadget" not in low


def test_report_contains_header():
    inv = {}
    add_item(inv, "Widget", 10, 2.50)
    report = generate_report(inv)
    assert "Inventory Report" in report
