"""Smart Library Management System core package."""

from .book import Book, EBook, PhysicalBook, book_from_dict
from .exceptions import (
    BookNotAvailableError,
    BookNotFoundError,
    BorrowError,
    DuplicateBookError,
    DuplicateMemberError,
    LibraryError,
    MemberNotFoundError,
)
from .library import Library
from .loan import Loan
from .member import Member

__all__ = [
    "Book",
    "EBook",
    "PhysicalBook",
    "book_from_dict",
    "BookNotAvailableError",
    "BookNotFoundError",
    "BorrowError",
    "DuplicateBookError",
    "DuplicateMemberError",
    "LibraryError",
    "MemberNotFoundError",
    "Library",
    "Loan",
    "Member",
]
