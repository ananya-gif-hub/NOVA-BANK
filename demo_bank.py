"""In-memory educational banking simulation; amounts are integer paise."""
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation


def paise(value, maximum=1_000_000):
    try:
        d = Decimal(str(value))
        if not d.is_finite() or not 0 < d <= maximum or d != d.quantize(Decimal("0.01")):
            raise ValueError
        return int(d * 100)
    except (InvalidOperation, ValueError, TypeError):
        raise ValueError(f"Enter a positive amount up to ₹{maximum:,}, with at most two decimal places.") from None


class Bank:
    def __init__(self):
        self.balance = 15_248_050
        self.credit_due = 1_284_000
        self.credit_max = 10_000_000
        self.hide = False
        self.notifications = True
        self.cards = {
            "Debit": dict(last4="0942", frozen=False, online=True, contactless=True, international=False, limit=5_000_000),
            "Credit": dict(last4="7018", frozen=False, online=True, contactless=True, international=False, limit=7_500_000),
        }
        self.transactions = [
            dict(date=(date.today()-timedelta(days=days)).isoformat(), description=name,
                 category=category, amount=amount*100, method=method)
            for days, name, category, amount, method in [
                (0,"Freshmart Grocery","Shopping",-1899,"Debit card"),
                (1,"Monthly Salary","Income",72000,"Account"),
                (3,"Cafe Fern","Food & Drinks",-425,"Debit card"),
                (5,"Streaming Subscription","Subscriptions",-649,"Debit card"),
                (8,"Electricity Bill","Utilities",-2180,"Account"),
                (11,"Online Shopping","Shopping",-3599,"Credit card"),
                (15,"ATM Withdrawal","Cash",-2500,"Account"),
            ]
        ]
        self.mandates = {
            1: dict(name="Streaming subscription", amount=64_900, day=12, active=True, last_paid=None),
            2: dict(name="Electricity bill", amount=218_000, day=18, active=True, last_paid=None),
            3: dict(name="Gym membership", amount=149_900, day=25, active=False, last_paid=None),
        }
        self.next_mandate = 4
        self.goals = {
            "Dream Vacation": dict(target=12_000_000, saved=3_850_000),
            "Emergency Fund": dict(target=20_000_000, saved=9_200_000),
            "New Laptop": dict(target=9_500_000, saved=6_100_000),
        }

    def record(self, name, category, amount, method="Account"):
        self.transactions.insert(0, dict(date=date.today().isoformat(), description=name,
                                       category=category, amount=amount, method=method))

    def debit(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient demo balance.")
        self.balance -= amount

    def move(self, mode, value, recipient=None):
        amount = paise(value)
        if mode == "Deposit":
            self.balance += amount
            self.record("Demo deposit", mode, amount)
        elif mode in ("Withdraw", "Transfer"):
            if mode == "Transfer" and recipient not in ("Jordan Smith (demo)", "Taylor Reed (demo)"):
                raise ValueError("Select a fictional beneficiary.")
            self.debit(amount)
            self.record("Transfer to " + recipient if mode == "Transfer" else "Demo withdrawal", mode, -amount)
        else:
            raise ValueError("Unknown operation.")

    def set_limit(self, kind, value):
        amount = paise(value, maximum=200_000)
        if amount < 50_000:
            raise ValueError("Minimum daily limit is ₹500.")
        self.cards[kind]["limit"] = amount

    def pay_credit(self, value):
        amount = paise(value)
        if amount > self.credit_due:
            raise ValueError("Amount exceeds demo credit bill.")
        self.debit(amount)
        self.credit_due -= amount
        self.record("Credit card bill payment", "Card Payment", -amount)

    def add_mandate(self, name, value, day):
        amount = paise(value)
        if not 1 <= day <= 28 or not isinstance(day, int):
            raise ValueError("Select a day from 1 to 28.")
        if name not in ("Music subscription", "Internet bill", "Water bill", "Fitness subscription"):
            raise ValueError("Select a fictional bill.")
        self.mandates[self.next_mandate] = dict(name=name, amount=amount, day=day, active=True, last_paid=None)
        self.next_mandate += 1

    def pay_mandate(self, key):
        m = self.mandates[key]
        if not m["active"]:
            raise ValueError("Activate this mandate first.")
        self.debit(m["amount"])
        m["last_paid"] = date.today().isoformat()
        self.record("AutoPay - " + m["name"], "AutoPay", -m["amount"])

    def fund_goal(self, name, value):
        amount = paise(value)
        goal = self.goals[name]
        if amount > goal["target"] - goal["saved"]:
            raise ValueError("Amount exceeds remaining goal.")
        self.debit(amount)
        goal["saved"] += amount
        self.record("Saved for " + name, "Savings Goal", -amount)

    def search(self, query="", category="All"):
        query = query.casefold().strip()
        return [t for t in self.transactions if (category == "All" or t["category"] == category)
                and query in " ".join(str(v) for v in t.values()).casefold()]

    def outflows(self):
        result = {}
        for t in self.transactions:
            if t["amount"] < 0:
                result[t["category"]] = result.get(t["category"], 0) - t["amount"]
        return result
