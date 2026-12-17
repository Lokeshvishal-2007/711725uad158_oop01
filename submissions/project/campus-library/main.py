from book import Book
from ebook import EBook
from library import Library

library = Library("Campus Library")

library.add(Book("Fluent Python", "Luciano Ramalho", 2))

library.add(
    Book.from_line("Automate the Boring Stuff;Al Sweigart;1")
)

library.add(EBook("Python Tricks", "Dan Bader", 5))

print(library.report())

print(library.find("Python Tricks").loan_days())

print(library.find("Dune"))