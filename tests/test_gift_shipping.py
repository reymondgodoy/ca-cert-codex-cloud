import unittest

from shop.gift_shipping import gift_shipping_cents


class GiftShippingTests(unittest.TestCase):
    def test_shipping_below_threshold(self):
        self.assertEqual(gift_shipping_cents(2400, 2000), 499)

    def test_coupon_preserves_free_shipping_at_threshold(self):
        self.assertEqual(gift_shipping_cents(5000, 4500), 0)

    def test_coupon_crosses_free_shipping_threshold(self):
        self.assertEqual(gift_shipping_cents(5500, 4400), 0)
