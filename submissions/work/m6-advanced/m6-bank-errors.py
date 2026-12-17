class BankError(Exception):
    pass


class InsufficientFunds(BankError):
    def __init__(self, needed, available):
        self.needed = needed
        self.available = available

        super().__init__(
            f"need {needed}, have {available}"
        )


class AccountFrozen(BankError):
    pass


class Account:
    def __init__(self, balance):
        self.balance = balance
        self.frozen = False

    def withdraw(self, amount):
        if self.frozen:
            raise AccountFrozen("account is frozen")

        if amount > self.balance:
            raise InsufficientFunds(amount, self.balance)

        self.balance -= amount


acc = Account(200)

try:
    acc.withdraw(500)
except InsufficientFunds as e:
    print("Refused:", e)
    print(e.needed - e.available, "short")

acc.frozen = True

try:
    acc.withdraw(10)
except BankError as e:
    print(type(e).__name__, "-", e)