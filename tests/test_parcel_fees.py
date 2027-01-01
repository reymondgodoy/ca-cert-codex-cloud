import unittest

from shop.parcel_fees import handling_fee


class ParcelFeeTests(unittest.TestCase):
    def test_zero_items(self):
        self.assertEqual(handling_fee(0), 0)

    def test_one_item(self):
        self.assertEqual(handling_fee(1), 47)

    def test_five_items(self):
        fee = handling_fee(5)
        self.assertIsInstance(fee, int)
        self.assertEqual(fee, 235)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            handling_fee(-1)
