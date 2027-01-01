def deposit_refund(containers: int, cents_per_container: int) -> int:
    """Return the deposit refund in cents for one receipt."""
    if not 0 <= containers <= 200:
        raise ValueError("containers must be between 0 and 200")
    if cents_per_container < 0:
        raise ValueError("cents_per_container must not be negative")
    return containers * cents_per_container
