import unittest
from demo_bank import Bank, paise


class BankTests(unittest.TestCase):
    def setUp(self):
        self.b = Bank()

    def test_money_validation(self):
        self.assertEqual(paise("1.23"), 123)
        for invalid in (0, -1, "NaN", "Infinity", 1.001, 1000001, "x"):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                paise(invalid)

    def test_transfer_deposit_withdraw_and_ledger(self):
        start = self.b.balance
        self.b.move("Deposit", 20.25)
        self.b.move("Transfer", 10.10, "Jordan Smith (demo)")
        self.b.move("Withdraw", 3.11)
        self.assertEqual(self.b.balance, start + 704)
        self.assertEqual([t["amount"] for t in self.b.transactions[:3]], [-311,-1010,2025])

    def test_invalid_actions_atomic(self):
        start, n = self.b.balance, len(self.b.transactions)
        for args in [("Withdraw", 1_000_000), ("Transfer", 10, "real recipient"), ("Other", 10)]:
            with self.assertRaises(ValueError):
                self.b.move(*args)
        self.assertEqual((self.b.balance,len(self.b.transactions)), (start,n))

    def test_credit_bill(self):
        start, due = self.b.balance, self.b.credit_due
        self.b.pay_credit(100)
        self.assertEqual((self.b.balance,self.b.credit_due), (start-10000,due-10000))
        with self.assertRaises(ValueError):
            self.b.pay_credit(20000)

    def test_cards(self):
        self.b.set_limit("Debit", 1500.25)
        self.assertEqual(self.b.cards["Debit"]["limit"], 150025)
        with self.assertRaises(ValueError):
            self.b.set_limit("Debit", 499)

    def test_mandates(self):
        self.b.add_mandate("Music subscription", 100, 15)
        start = self.b.balance
        self.b.pay_mandate(4)
        self.assertEqual(self.b.balance, start-10000)
        self.assertIsNotNone(self.b.mandates[4]["last_paid"])
        self.b.mandates[4]["active"] = False
        with self.assertRaises(ValueError):
            self.b.pay_mandate(4)
        self.assertEqual(self.b.balance, start-10000)
        self.b.mandates.pop(4)
        self.assertNotIn(4,self.b.mandates)

    def test_savings(self):
        start = self.b.balance
        goal = self.b.goals["New Laptop"]
        old_saved = goal["saved"]
        self.b.fund_goal("New Laptop", 1000)
        self.assertEqual((self.b.balance,goal["saved"]), (start-100000,old_saved+100000))
        with self.assertRaises(ValueError):
            self.b.fund_goal("New Laptop", 50000)

    def test_search_and_outflows(self):
        self.assertEqual(len(self.b.search("SHOPPING", "Shopping")), 2)
        self.assertEqual(self.b.outflows()["Shopping"], 549800)
        self.assertEqual(self.b.search("missing"), [])

    def test_sessions_isolated(self):
        other = Bank()
        self.b.move("Deposit", 10)
        self.b.cards["Debit"]["frozen"] = True
        self.assertEqual(other.balance, 15248050)
        self.assertFalse(other.cards["Debit"]["frozen"])


if __name__ == "__main__":
    unittest.main()
