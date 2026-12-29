from .pricing import cash_rounded_cents


def payable_cash(cents: int) -> int:
    """Return the cash amount due in cents."""
    return cash_rounded_cents(cents)
