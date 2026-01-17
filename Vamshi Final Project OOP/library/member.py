"""
Member model representing a library user.
"""

from __future__ import annotations

from typing import Dict, List, Optional

from .book import Book
from .exceptions import BorrowError


class Member:
    """
    Represents a library member who can borrow and return books.
    """

    def __init__(
        self,
        member_id: str,
        name: str,
        borrowed_books: Optional[List[Book]] = None,
    ) -> None:
        self._member_id = member_id
        self._name = name
        self._borrowed_books: List[Book] = borrowed_books or []

    @property
    def member_id(self) -> str:
        """Unique member identifier."""
        return self._member_id

    @property
    def name(self) -> str:
        """Member name."""
        return self._name

    @property
    def borrowed_books(self) -> List[Book]:
        """List of books currently borrowed by the member."""
        return list(self._borrowed_books)

    def borrow_book(self, book: Book) -> None:
        """
        Borrow a book for the member.

        Raises
        ------
        BorrowError
            If the book is already borrowed by this member.
        """
        if book in self._borrowed_books:
            raise BorrowError(f"Member '{self.name}' already borrowed '{book.title}'.")

        book.borrow()
        self._borrowed_books.append(book)

    def return_book(self, book: Book) -> None:
        """
        Return a book previously borrowed by the member.

        Raises
        ------
        BorrowError
            If the member does not have the book.
        """
        if book not in self._borrowed_books:
            raise BorrowError(f"Member '{self.name}' does not have '{book.title}'.")

        book.return_book()
        self._borrowed_books.remove(book)

    def to_dict(self) -> Dict[str, object]:
        """Serialize the member and their borrowed book IDs."""
        return {
            "member_id": self.member_id,
            "name": self.name,
            "borrowed_book_ids": [book.id for book in self._borrowed_books],
        }

    def __eq__(self, other: object) -> bool:
        """Members are equal when their IDs match."""
        if not isinstance(other, Member):
            return False
        return self.member_id == other.member_id

    def __str__(self) -> str:
        borrowed_titles = ", ".join(book.title for book in self._borrowed_books) or "none"
        return f"Member<{self.member_id}> {self.name} (borrowed: {borrowed_titles})"
