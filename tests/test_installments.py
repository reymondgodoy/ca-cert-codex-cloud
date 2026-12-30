import unittest

from shop.installments import outstanding_cents


class InstallmentTests(unittest.TestCase):
    def test_empty_payments(self):
        self.assertEqual(outstanding_cents(100, []), 100)

    def test_partial_payment_generator(self):
        payments = (amount for amount in [20, 0, 30])
        self.assertEqual(outstanding_cents(100, payments), 50)

    def test_exact_payoff(self):
        self.assertEqual(outstanding_cents(100, [40, 60]), 0)

    def test_overpayment(self):
        self.assertEqual(outstanding_cents(100, [80, 30]), 0)

    def test_late_invalid_payment(self):
        with self.assertRaises(ValueError):
            outstanding_cents(100, [100, -1])

    def test_invalid_amounts(self):
        for amount in [-1, True, False, 1.0, "1", None]:
            with self.subTest(total=amount), self.assertRaises(ValueError):
                outstanding_cents(amount, [])
            with self.subTest(payment=amount), self.assertRaises(ValueError):
                outstanding_cents(100, [110, amount])

    def test_large_integers(self):
        self.assertEqual(outstanding_cents(10**100 + 1, [10**100]), 1)
