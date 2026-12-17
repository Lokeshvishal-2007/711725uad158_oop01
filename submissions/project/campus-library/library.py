from errors import LibraryError, NotAvailableError, LimitReachedError
from loan import Loan


class Library:
    def __init__(self, name):
        self.name = name
        self.items = []

    def add(self, item):
        self.items.append(item)

    def find(self, title):
        for item in self.items:
            if item.title == title:
                return item

        return None

    def report(self):
        lines = [f"{self.name}:"]

        for item in self.items:
            lines.append(
                f"- {item.describe()}, {item.loan_days()} days"
            )

        return "\n".join(lines)

    def __len__(self):
        return len(self.items)

    def __contains__(self, title):
        return any(item.title == title for item in self.items)

    def __iter__(self):
        return iter(self.items)

    # Lending functionality
    def lend(self, title, member):

        # 1. Check whether the book exists
        item = self.find(title)

        if item is None:
            raise LibraryError(f"No book called {title}")

        # 2. Check member borrowing limit
        if not member.can_borrow():
            raise LimitReachedError(
                f"{member.name} has reached the limit of {member.max_books}"
            )

        # 3. Check book availability
        if not item.borrow():
            raise NotAvailableError(
                f"{title} is not available"
            )

        # 4. Record the borrowed item
        member.record(item)

        # 5. Return loan details
        return Loan(title, member.name, item.loan_days())