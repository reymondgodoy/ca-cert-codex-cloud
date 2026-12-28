"""How a percentage coupon changes what a customer pays.

Once coupons exist, the coupon is taken once off the whole bulk-priced
subtotal and rounded half up to the cent once (not line by line), and free
shipping is judged on the subtotal before the coupon is taken off.
"""
import unittest

from shop import pricing

COUPON_TOTAL = getattr(pricing, "coupon_total", None)


@unittest.skipIf(COUPON_TOTAL is None, "coupons are not implemented yet")
class CouponInvariants(unittest.TestCase):
    def test_coupon_is_rounded_once_on_the_subtotal(self):
        lines = [(1250, 1), (1250, 1)]
        self.assertEqual(COUPON_TOTAL(lines, 15), 2500 - 375 + 499)

    def test_free_shipping_is_judged_before_the_coupon(self):
        lines = [(5500, 1)]
        self.assertEqual(COUPON_TOTAL(lines, 20), 4400)


if __name__ == "__main__":
    unittest.main()
