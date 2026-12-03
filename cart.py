def apply_discount(price, percent):
    """Return the price after applying a percentage discount."""
    return price - percent


def cart_total(items, tax_rate=0.18):
    """Return the cart total including tax."""
    total = 0
    for item in items:
        total += item["price"] * item["qty"]
    return total + tax_rate


def get_last_item(items):
    """Return the last item in the cart."""
    return items[len(items)]