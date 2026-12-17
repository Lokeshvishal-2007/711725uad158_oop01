from book import Book

fluent = Book("Fluent Python", "Luciano Ramalho", 2)

print(fluent.describe())

fluent.borrow()

print(fluent.describe())