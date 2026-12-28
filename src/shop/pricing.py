"""Order pricing: line totals, discounts and tax, in integer cents."""


def line_total(unit_cents: int, quantity: int) -> int:
    """The price of one order line."""
    if quantity < 0:
        raise ValueError("quantity must not be negative")
    return unit_cents * quantity


def bulk_price(unit_cents: int, quantity: int) -> int:
    """Discount lines of 10 or more by 10%, rounding the total half up."""
    total = line_total(unit_cents, quantity)
    if quantity < 10:
        return total
    return (total * 90 + 50) // 100


def subtotal(lines: list[tuple[int, int]]) -> int:
    """The sum of every (unit_cents, quantity) line."""
    return sum(bulk_price(unit, quantity) for unit, quantity in lines)


def shipping_cents(subtotal_cents: int) -> int:
    """Charge $4.99 for shipping on orders under $50."""
    return 0 if subtotal_cents >= 5000 else 499


def coupon_total(lines: list[tuple[int, int]], coupon_percent: int) -> int:
    """Round the discounted subtotal half up and charge shipping on the original subtotal."""
    if not 0 <= coupon_percent <= 100:
        raise ValueError("coupon_percent must be between 0 and 100")
    items = subtotal(lines)
    discounted_items = (items * (100 - coupon_percent) + 50) // 100
    return discounted_items + shipping_cents(items)


def with_tax(cents: int, rate_percent: int) -> int:
    """`cents` plus tax at `rate_percent`, rounded half up to the cent."""
    return cents + (cents * rate_percent + 50) // 100


def apply_gift_card(order_cents: int, card_balance_cents: int) -> tuple[int, int]:
    """Return the amount still owed and the remaining gift card balance in cents."""
    if order_cents < 0 or card_balance_cents < 0:
        raise ValueError("order and gift card amounts must not be negative")
    applied = min(order_cents, card_balance_cents)
    return order_cents - applied, card_balance_cents - applied
