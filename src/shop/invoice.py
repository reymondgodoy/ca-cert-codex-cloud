from shop.pricing import bulk_price, shipping_cents


def invoice(lines):
    """Group order lines by SKU and return discounted totals in cents."""
    try:
        lines = iter(lines)
    except TypeError as exc:
        raise ValueError("expected an iterable of order lines") from exc

    grouped = {}
    for line in lines:
        try:
            sku, unit_cents, quantity = line
        except (TypeError, ValueError) as exc:
            raise ValueError("expected SKU, unit price and quantity") from exc

        if not isinstance(sku, str) or not sku.isascii() or not sku.isalnum():
            raise ValueError("SKU must be a nonempty ASCII alphanumeric string")
        if type(unit_cents) is not int or unit_cents < 0:
            raise ValueError("unit price must be a nonnegative integer")
        if type(quantity) is not int or quantity <= 0:
            raise ValueError("quantity must be a positive integer")

        price, count = grouped.get(sku, (unit_cents, 0))
        if price != unit_cents:
            raise ValueError("inconsistent unit prices for the same SKU")
        grouped[sku] = (price, count + quantity)

    items = [
        (sku, count, bulk_price(price, count))
        for sku, (price, count) in grouped.items()
    ]
    subtotal = sum(amount for _, _, amount in items)
    shipping = shipping_cents(subtotal) if items else 0
    return {
        "items": items,
        "subtotal_cents": subtotal,
        "shipping_cents": shipping,
        "total_cents": subtotal + shipping,
    }
