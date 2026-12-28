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


def split_bill(total_cents: int, people: int) -> list[int]:
    """Split evenly, giving the first people one extra cent each as needed."""
    if people < 1:
        raise ValueError("people must be at least 1")
    share, remainder = divmod(total_cents, people)
    return [share + 1] * remainder + [share] * (people - remainder)
