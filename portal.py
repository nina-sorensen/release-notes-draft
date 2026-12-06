"""Pennywhistle Print Works — order portal core logic.

Small print shop: customers order business cards, flyers and posters.
This module holds the pricing rules used by the order form.
"""

# paper stock choices and price per sheet (cents)
STOCK = {
    "standard": 12,
    "recycled": 15,
    "linen": 24,
}

# product base prices (cents)
PRODUCTS = {
    "business-cards": 4900,
    "flyers": 2900,
    "posters": 8900,
}


def sheet_price(stock):
    """Price per sheet for a stock name."""
    if stock not in STOCK:
        raise ValueError(f"unknown stock: {stock}")
    return STOCK[stock]


def product_price(product):
    """Base price for a product."""
    if product not in PRODUCTS:
        raise ValueError(f"unknown product: {product}")
    return PRODUCTS[product]


def bulk_discount(quantity):
    """Discount percent for large orders.

    10% from 100 items, 15% from 250 items.
    """
    if quantity >= 250:
        return 15
    if quantity >= 100:
        return 10
    return 0


def order_total(product, quantity, stock):
    """Total price in cents for one order line."""
    if quantity < 1:
        raise ValueError("quantity must be at least 1")
    base = product_price(product) * quantity
    # every 50 items uses one printing sheet batch
    sheets = (quantity + 49) // 50 * 25 * sheet_price(stock)
    total = base + sheets
    discount = bulk_discount(quantity)
    if discount:
        total = int(total * (100 - discount) / 100)
    return total


def reference_code(order_id):
    """Customer-facing reference code for receipts."""
    return f"PW-{order_id:05d}"
