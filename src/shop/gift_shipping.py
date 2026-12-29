from .pricing import shipping_cents


def gift_shipping_cents(original_cents: int, discounted_cents: int) -> int:
    """Calculate gift shipping from the subtotal before the coupon."""
    return shipping_cents(original_cents)
