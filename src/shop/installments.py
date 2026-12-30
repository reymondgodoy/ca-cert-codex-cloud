def _validate_cents(amount):
    if isinstance(amount, bool) or not isinstance(amount, int) or amount < 0:
        raise ValueError("Amounts must be nonnegative integer cents")


def outstanding_cents(total, payments):
    """Return the unpaid balance after validating every payment."""
    _validate_cents(total)
    balance = total
    for payment in payments:
        _validate_cents(payment)
        balance -= payment
    return max(0, balance)
