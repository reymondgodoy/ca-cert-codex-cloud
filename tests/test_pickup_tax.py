import unittest

from shop.pickup_tax import pickup_tax


class PickupTaxTests(unittest.TestCase):
    def test_zero_subtotal_or_rate(self):
        self.assertEqual(pickup_tax(0, 7), 0)
        self.assertEqual(pickup_tax(200, 0), 0)

    def test_exact_tax_only(self):
        tax = pickup_tax(200, 7)
        self.assertIsInstance(tax, int)
        self.assertEqual(tax, 14)

    def test_rounds_half_cent_up(self):
        self.assertEqual(pickup_tax(124, 10), 12)
        self.assertEqual(pickup_tax(125, 10), 13)
