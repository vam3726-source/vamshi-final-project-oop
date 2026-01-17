"""
Book hierarchy defining the common contract for all book types.

The base `Book` class is abstract to enforce a consistent interface for
all concrete book types.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Dict, Type

from .exceptions import BookNotAvailableError


class Book(ABC):
    """
    Represents a generic book in the library.

    This abstract class defines the shared structure and required
    behaviors for all book types.
    """

    def __init__(self, book_id: str, title: str, author: str) -> None:
        self._id = book_id
        self._title = title
        self._author = author

    @property
    def id(self) -> str:
        """Unique identifier for the book."""
        return self._id

    @property
    def title(self) -> str:
        """Book title."""
        return self._title

    @property
    def author(self) -> str:
        """Book author."""
        return self._author

    def __eq__(self, other: object) -> bool:
        """Books are equal when their IDs match."""
        if not isinstance(other, Book):
            return False
        return self.id == other.id

    def __str__(self) -> str:
        """Readable representation of the book."""
        return f"{self.__class__.__name__}<{self.id}> {self.title} by {self.author}"

    @abstractmethod
    def borrow(self) -> None:
        """Attempt to borrow the book."""

    @abstractmethod
    def return_book(self) -> None:
        """Return the book to the library."""

    @abstractmethod
    def to_dict(self) -> Dict[str, object]:
        """Serialize the book into a dictionary suitable for JSON."""


class PhysicalBook(Book):
    """
    Represents a physical copy of a book that can run out of stock.
    """

    def __init__(
        self, book_id: str, title: str, author: str, available_copies: int = 1
    ) -> None:
        super().__init__(book_id, title, author)
        self._available_copies = available_copies

    @property
    def available_copies(self) -> int:
        """Number of available copies."""
        return self._available_copies

    def borrow(self) -> None:
        """Decrease available copies when a borrow succeeds."""
        if self._available_copies <= 0:
            raise BookNotAvailableError(f"No copies available for '{self.title}'.")
        self._available_copies -= 1

    def return_book(self) -> None:
        """Increase available copies when a book is returned."""
        self._available_copies += 1

    def to_dict(self) -> Dict[str, object]:
        """Serialize the physical book, including availability."""
        return {
            "type": "physical",
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "available_copies": self.available_copies,
        }

    def __str__(self) -> str:
        base = super().__str__()
        return f"{base} (copies left: {self.available_copies})"


class EBook(Book):
    """
    Represents an electronic book with unlimited availability.
    """

    def __init__(self, book_id: str, title: str, author: str, file_size_mb: float) -> None:
        super().__init__(book_id, title, author)
        self._file_size_mb = file_size_mb

    @property
    def file_size_mb(self) -> float:
        """File size of the eBook in megabytes."""
        return self._file_size_mb

    def borrow(self) -> None:
        """
        Borrowing an eBook never runs out of stock.

        The method exists to satisfy the common interface.
        """
        return None

    def return_book(self) -> None:
        """
        Returning an eBook is a no-op.

        Included for interface consistency.
        """
        return None

    def to_dict(self) -> Dict[str, object]:
        """Serialize the ebook, including file size."""
        return {
            "type": "ebook",
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "file_size_mb": self.file_size_mb,
        }

    def __str__(self) -> str:
        base = super().__str__()
        return f"{base} (file size: {self.file_size_mb} MB)"


_BOOK_TYPES: Dict[str, Type[Book]] = {"physical": PhysicalBook, "ebook": EBook}


def book_from_dict(data: Dict[str, object]) -> Book:
    """
    Recreate a Book subclass from serialized data.

    Parameters
    ----------
    data:
        Dictionary produced by `Book.to_dict`.

    Returns
    -------
    Book
        Concrete book instance.

    Raises
    ------
    KeyError
        If the type is missing or unsupported.
    """
    book_type = data.get("type")
    if book_type not in _BOOK_TYPES:
        raise KeyError(f"Unsupported book type: {book_type}")

    if book_type == "physical":
        return PhysicalBook(
            book_id=str(data["id"]),
            title=str(data["title"]),
            author=str(data["author"]),
            available_copies=int(data.get("available_copies", 0)),
        )

    return EBook(
        book_id=str(data["id"]),
        title=str(data["title"]),
        author=str(data["author"]),
        file_size_mb=float(data.get("file_size_mb", 0.0)),
    )
