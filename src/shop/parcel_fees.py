from .pricing import line_total

HANDLING_CENTS_PER_ITEM = 47


def handling_fee(quantity: int) -> int:
    """Return the parcel handling fee in cents."""
    return line_total(HANDLING_CENTS_PER_ITEM, quantity)
