from .pricing import with_tax


def delivery_slot_charge(cents: int, rate_percent: int) -> int:
    """Return the delivery slot fee including tax, in integer cents."""
    return with_tax(cents, rate_percent)
