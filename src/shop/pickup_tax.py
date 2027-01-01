def pickup_tax(subtotal_cents: int, rate_percent: int) -> int:
    """Return pickup tax in cents, rounding half cents up."""
    return (subtotal_cents * rate_percent + 50) // 100
