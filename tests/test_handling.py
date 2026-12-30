import unittest

from shop.handling import handling_charge


class HandlingTests(unittest.TestCase):
    def test_includes_tax_in_integer_cents(self):
        total = handling_charge(250, 8)
        self.assertIsInstance(total, int)
        self.assertEqual(total, 270)

    def test_rounds_tax_half_up(self):
        self.assertEqual(handling_charge(249, 1), 251)
        self.assertEqual(handling_charge(250, 1), 253)
        self.assertEqual(handling_charge(251, 1), 254)


if __name__ == "__main__":
    unittest.main()
