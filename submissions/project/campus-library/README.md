# Campus Library

A lending system for a college library, built one module at a time: books and e-books, members with borrowing limits, one shelf for every kind of item, readable printing, and clear errors when a loan is refused. It ends as eight Python files of cooperating classes.

The file `main.py` is the one that runs. Steps done: 0 of 6.

## What it does when it's finished

Asha may borrow 2 books and asks for five titles, and the library either lends each one or says why not:

```text
Lent: Loan(title='Automate the Boring Stuff', member='Asha', days=14)
NotAvailableError: Automate the Boring Stuff is not available
Lent: Loan(title='Python Tricks', member='Asha', days=7)
LimitReachedError: Asha has reached the limit of 2
LibraryError: No book called Dune
Asha has 2 books
```

The finished project has eight files: `main.py` runs it; `item.py` holds the abstract `Item`; `book.py` and `ebook.py` hold `Book` and `EBook`; `member.py` holds `Member`; `library.py` holds `Library`; `errors.py` holds the exception classes; and `loan.py` holds the `Loan` dataclass.
