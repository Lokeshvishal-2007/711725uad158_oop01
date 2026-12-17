class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            return True
        else:
            return False

    def statement(self):
        return f"{self.owner}: {self.balance}"


acc = BankAccount("Asha")

acc.deposit(200)

print(acc.withdraw(50))
print(acc.withdraw(500))
print(acc.statement())