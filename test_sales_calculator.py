import unittest
from sales_calculator import billing


class BillingTests(unittest.TestCase):
    def test_no_invoice(self):
        self.assertEqual(billing(10, 50000, []), (500000, 0, 500000, 0))

    def test_partial(self):
        self.assertEqual(billing(10, 50000, [6]), (500000, 300000, 200000, 60))

    def test_full(self):
        self.assertEqual(billing(10, 50000, [6, 4]), (500000, 500000, 0, 100))

    def test_excess(self):
        with self.assertRaises(ValueError):
            billing(10, 50000, [6, 5])

    def test_invalid_input(self):
        for args in [(0, 50000, []), (10, -1, []), (10, 50000, [-1])]:
            with self.assertRaises(ValueError):
                billing(*args)
