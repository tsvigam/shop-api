from pricing import calculate_quote
import pytest

def test_check_pricing():
    products = [
        {"id": 2, "name": "Pencil", "price": 3},
        {"id": 4, "name": "Pen", "price": 7},
    ]

    items = [
        {"product_id": 2, "quantity": 3},
        {"product_id": 4, "quantity": 2},
    ]
    assert calculate_quote(items,products)==23
def test_check_pricing_by_zero_items():
    products = [
        {"id": 2, "name": "Pencil", "price": 3},
        {"id": 4, "name": "Pen", "price": 7},
    ]
    items = []
    assert calculate_quote(items,products)==0
 
def test_check_pricing_by_unknown_item():
    products = [
        {"id": 2, "name": "Pencil", "price": 3},
        {"id": 4, "name": "Pen", "price": 7},
    ]

    items = [
        {"product_id": 4, "quantity": 2},
        {"product_id": 999, "quantity": 1},
    ]
    with pytest.raises(ValueError):
        calculate_quote(items, products)
def test_pricing_by_zero_negative_quantity():
    products = [
        {"id": 2, "name": "Pencil", "price": 3},
        {"id": 4, "name": "Pen", "price": 7},
    ]

    items = [
        {"product_id": 2, "quantity": -1},
        {"product_id": 4, "quantity": 0},
    ]
    with pytest.raises(ValueError):
        calculate_quote([items[0]], products)
    with pytest.raises(ValueError):
        calculate_quote([items[1]], products)