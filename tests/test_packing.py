import unittest

from shop.packing import packing_charge


class PackingTests(unittest.TestCase):
    def test_fee_includes_tax_in_integer_cents(self):
        total = packing_charge(250, 8)
        self.assertIsInstance(total, int)
        self.assertEqual(total, 270)

    def test_tax_rounds_half_up(self):
        self.assertEqual(packing_charge(49, 1), 49)
        self.assertEqual(packing_charge(50, 1), 51)
        self.assertEqual(packing_charge(51, 1), 52)


if __name__ == "__main__":
    unittest.main()
