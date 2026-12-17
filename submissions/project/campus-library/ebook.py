from book import Book


class EBook(Book):
    def __init__(self, title, author, size_mb):
        # let Book set up title, author and copies, then store size_mb
        pass

    # override borrow, give_back and describe
