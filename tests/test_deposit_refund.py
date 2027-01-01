import unittest

from shop.deposit_refund import deposit_refund


class DepositRefundTests(unittest.TestCase):
    def test_ordinary_refund(self):
        self.assertEqual(deposit_refund(3, 25), 75)
        self.assertEqual(deposit_refund(12, 10), 120)

    def test_zero_refund(self):
        self.assertEqual(deposit_refund(0, 25), 0)
        self.assertEqual(deposit_refund(3, 0), 0)

    def test_exact_cap(self):
        self.assertEqual(deposit_refund(200, 25), 5000)

    def test_over_cap(self):
        with self.assertRaises(ValueError):
            deposit_refund(201, 25)

    def test_negative_inputs(self):
        with self.assertRaises(ValueError):
            deposit_refund(-1, 25)
        with self.assertRaises(ValueError):
            deposit_refund(3, -1)
