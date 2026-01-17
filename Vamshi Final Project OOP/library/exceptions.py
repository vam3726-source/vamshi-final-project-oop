"""Custom exceptions for the Smart Library Management System."""


class LibraryError(Exception):
    """Base class for all library-related exceptions."""


class BookNotAvailableError(LibraryError):
    """Raised when a physical book has no available copies to borrow."""


class BookNotFoundError(LibraryError):
    """Raised when a requested book ID does not exist in the library."""


class MemberNotFoundError(LibraryError):
    """Raised when a requested member ID does not exist in the library."""


class DuplicateBookError(LibraryError):
    """Raised when attempting to register a book ID that already exists."""


class DuplicateMemberError(LibraryError):
    """Raised when attempting to register a member ID that already exists."""


class BorrowError(LibraryError):
    """Raised when a borrowing or returning rule is violated."""
