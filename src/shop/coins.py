from .pricing import cash_rounded_cents


def payable_cash(cents: int) -> int:
    return cash_rounded_cents(cents)
