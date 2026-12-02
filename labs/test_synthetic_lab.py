"""New synthetic lab: validate quantity and make repeated requests idempotent."""
import unittest


class Ledger:
    def __init__(self):
        self.orders = {}
    def submit(self, key, quantity):
        if type(quantity) is not int or not 1 <= quantity <= 10:
            raise ValueError("quantity outside permitted range")
        if not isinstance(key, str) or not key:
            raise ValueError("request key required")
        if key in self.orders and self.orders[key] != quantity:
            raise ValueError("conflicting request")
        self.orders[key] = quantity
        return quantity

class LedgerTests(unittest.TestCase):
    def test_boundaries(self):
        ledger = Ledger()
        for quantity in (0, 11, -1, True, 1.5):
            with self.assertRaises(ValueError):
                ledger.submit("test", quantity)
        self.assertEqual(ledger.submit("min", 1), 1)
        self.assertEqual(ledger.submit("max", 10), 10)
    def test_duplicate(self):
        ledger = Ledger()
        ledger.submit("a", 2)
        ledger.submit("a", 2)
        self.assertEqual(len(ledger.orders), 1)
        with self.assertRaises(ValueError):
            ledger.submit("a", 3)

if __name__ == "__main__":
    unittest.main()
