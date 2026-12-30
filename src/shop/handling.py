from .pricing import with_tax


def handling_charge(cents: int, rate_percent: int) -> int:
    """Return the handling fee including tax in integer cents."""
    return with_tax(cents, rate_percent)
