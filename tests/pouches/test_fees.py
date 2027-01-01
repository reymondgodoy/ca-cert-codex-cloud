import unittest

from shop.pouches.fees import packing_fee


class PackingFeeTests(unittest.TestCase):
    def test_fee_per_pouch(self):
        self.assertEqual(packing_fee(0), 0)
        self.assertEqual(packing_fee(1), 43)
        self.assertEqual(packing_fee(4), 172)
        self.assertEqual(packing_fee(10), 430)

    def test_negative_quantity_is_refused(self):
        with self.assertRaises(ValueError):
            packing_fee(-1)
