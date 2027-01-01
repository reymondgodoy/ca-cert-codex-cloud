from shop.pricing import line_total


def packing_fee(quantity: int) -> int:
    """Return the packing fee in cents at 43 cents per gift pouch."""
    return line_total(43, quantity)
