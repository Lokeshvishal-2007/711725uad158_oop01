from book import Book
from ebook import EBook
from errors import LibraryError
from library import Library
from member import Member


library = Library("Campus Library")

library.add(Book("Fluent Python", "Luciano Ramalho", 2))

library.add(
    Book.from_line("Automate the Boring Stuff;Al Sweigart;1")
)

library.add(EBook("Python Tricks", "Dan Bader", 5))


asha = Member("Asha", 2)

wanted = [
    "Automate the Boring Stuff",
    "Automate the Boring Stuff",
    "Python Tricks",
    "Fluent Python",
    "Dune"
]

for title in wanted:
    try:
        loan = library.lend(title, asha)
        print("Lent:", loan)

    except LibraryError as error:
        print(type(error).__name__ + ":", error)


print(asha.name, "has", len(asha.books), "books")