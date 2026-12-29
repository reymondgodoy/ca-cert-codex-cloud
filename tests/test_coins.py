import unittest

from shop.coins import payable_cash


class CoinTests(unittest.TestCase):
    def test_zero_payment(self):
        self.assertEqual(payable_cash(0), 0)

    def test_cashier_coin_boundary(self):
        self.assertEqual(payable_cash(2), 0)
        self.assertEqual(payable_cash(3), 5)
        self.assertEqual(payable_cash(7), 5)
        self.assertEqual(payable_cash(8), 10)
        self.assertEqual(payable_cash(1002), 1000)
        self.assertEqual(payable_cash(1003), 1005)
