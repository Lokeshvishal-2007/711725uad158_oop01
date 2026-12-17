class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def pay(self):
        return self.salary

    def describe(self):
        return f"{self.name}: {self.pay()}"


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def pay(self):
        return super().pay() + self.bonus


class Intern(Employee):
    def __init__(self, name, stipend):
        super().__init__(name, 0)
        self.stipend = stipend

    def pay(self):
        return self.stipend


staff = [
    Employee("Asha", 60000),
    Manager("Meena", 80000, 5000),
    Intern("Ravi", 12000)
]

for person in staff:
    print(person.describe())