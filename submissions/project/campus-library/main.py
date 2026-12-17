from book import Book
from ebook import EBook
from library import Library

library = Library("Campus Library")

library.add(Book("Fluent Python", "Luciano Ramalho", 2))

library.add(
    Book.from_line("Automate the Boring Stuff;Al Sweigart;1")
)

library.add(EBook("Python Tricks", "Dan Bader", 5))

print(len(library))

print("Fluent Python" in library)
print("Dune" in library)

for item in library:
    print(item)

print(repr(library.find("Fluent Python")))

print(Book("Emma", "Jane Austen") == Book("Emma", "Jane Austen", 3))