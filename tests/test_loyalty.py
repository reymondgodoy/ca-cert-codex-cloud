import unittest

from shop.loyalty import loyalty_discount


class LoyaltyTests(unittest.TestCase):
    def test_rounds_down_to_integer_cents(self):
        self.assertEqual(loyalty_discount(0), 0)
        discount = loyalty_discount(125)
        self.assertIsInstance(discount, int)
        self.assertEqual(discount, 12)

    def test_cap_boundary(self):
        self.assertEqual(loyalty_discount(2999), 299)
        self.assertEqual(loyalty_discount(3000), 300)
        self.assertEqual(loyalty_discount(3010), 300)

    def test_negative_subtotal(self):
        with self.assertRaises(ValueError):
            loyalty_discount(-1)
