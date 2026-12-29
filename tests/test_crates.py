import unittest

from shop.crates import crate_price


class CratePriceTests(unittest.TestCase):
    def test_full_price_below_threshold(self):
        self.assertEqual(crate_price(100, 9), 900)

    def test_discount_at_threshold(self):
        self.assertEqual(crate_price(125, 10), 1125)
