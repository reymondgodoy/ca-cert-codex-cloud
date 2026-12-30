from .pricing import with_tax


def packing_charge(cents: int, rate_percent: int) -> int:
    """Return the packing fee including tax, in integer cents."""
    return with_tax(cents, rate_percent)
