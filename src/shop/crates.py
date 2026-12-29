from .pricing import bulk_price


def crate_price(unit_cents: int, count: int) -> int:
    return bulk_price(unit_cents, count)
