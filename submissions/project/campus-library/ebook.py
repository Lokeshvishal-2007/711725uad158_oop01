from book import Book


class EBook(Book):
    def __init__(self, title, author, size_mb):
        super().__init__(title, author, copies=1)
        self.size_mb = size_mb

    def borrow(self):
        return True

    def give_back(self):
        pass

    def describe(self):
        return f"{self.title} by {self.author} (e-book, {self.size_mb} MB)"

    def loan_days(self):
        return 7

    def __repr__(self):
        return f"EBook({self.title!r}, {self.author!r}, {self.size_mb})"