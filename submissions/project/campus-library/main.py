from book import Book
from ebook import EBook
from member import Member

fluent = Book("Fluent Python", "Luciano Ramalho", 2)
print(fluent.describe())
fluent.borrow()
print(fluent.describe())

asha = Member("Asha", 2)
print(asha.name, "can borrow", asha.max_books, "books")

boring = Book.from_line("Automate the Boring Stuff;Al Sweigart;1")
print(boring.describe())

tricks = EBook("Python Tricks", "Dan Bader", 5)
tricks.borrow()
tricks.borrow()

print(tricks.describe())
print(isinstance(tricks, Book))