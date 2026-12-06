"""Tests for the order portal pricing rules."""

import pytest

import portal


def test_stock_prices():
    assert portal.sheet_price("standard") == 12
    assert portal.sheet_price("recycled") == 15
    assert portal.sheet_price("linen") == 24


def test_unknown_stock():
    with pytest.raises(ValueError):
        portal.sheet_price("velvet")


def test_product_prices():
    assert portal.product_price("business-cards") == 4900
    assert portal.product_price("flyers") == 2900
    assert portal.product_price("posters") == 8900


def test_bulk_discount_thresholds():
    assert portal.bulk_discount(50) == 0
    assert portal.bulk_discount(100) == 10
    assert portal.bulk_discount(249) == 10
    assert portal.bulk_discount(250) == 15


def test_order_total_small():
    # 10 flyers on standard stock: 10 * 2900 + 1 * 25 * 12 = 29300
    assert portal.order_total("flyers", 10, "standard") == 29300


def test_order_total_bulk():
    # 250 business cards on recycled stock:
    # base 250 * 4900 = 1225000, sheets (250+49)//50*25 = 100 * 25 * 15 = 37500
    # total 1262500, 15% discount -> 1073125
    total = portal.order_total("business-cards", 250, "recycled")
    assert total == 1073125, f"expected bulk total 1073125 for 250 cards, got {total}"


def test_order_total_rejects_zero():
    with pytest.raises(ValueError):
        portal.order_total("posters", 0, "linen")


def test_reference_code_format():
    assert portal.reference_code(42) == "PW-00042"
    assert portal.reference_code(123456) == "PW-123456"
