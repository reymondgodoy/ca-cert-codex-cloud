def loyalty_discount(subtotal_cents: int) -> int:
    """Return 10% of the subtotal, rounded down and capped at 300 cents."""
    if subtotal_cents < 0:
        raise ValueError("subtotal must not be negative")
    return min(subtotal_cents // 10, 300)
