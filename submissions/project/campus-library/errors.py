class LibraryError(Exception):
    pass


class NotAvailableError(LibraryError):
    pass


class LimitReachedError(LibraryError):
    pass