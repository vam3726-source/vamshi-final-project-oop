"""
System controller coordinating books, members, and loans.
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

from .book import Book, book_from_dict
from .exceptions import (
    BookNotFoundError,
    BorrowError,
    DuplicateBookError,
    DuplicateMemberError,
    MemberNotFoundError,
)
from .loan import Loan
from .member import Member


class Library:
    """
    Central class that manages all library operations.
    """

    def __init__(
        self,
        books: Optional[Dict[str, Book]] = None,
        members: Optional[Dict[str, Member]] = None,
        loans: Optional[List[Loan]] = None,
    ) -> None:
        self._books: Dict[str, Book] = books or {}
        self._members: Dict[str, Member] = members or {}
        self._loans: List[Loan] = loans or []

    @property
    def books(self) -> Dict[str, Book]:
        """Dictionary of books keyed by ID."""
        return dict(self._books)

    @property
    def members(self) -> Dict[str, Member]:
        """Dictionary of members keyed by ID."""
        return dict(self._members)

    @property
    def loans(self) -> List[Loan]:
        """List of active loans."""
        return list(self._loans)

    def add_book(self, book: Book) -> None:
        """
        Register a book with the library.

        Raises
        ------
        DuplicateBookError
            If the book ID already exists.
        """
        if book.id in self._books:
            raise DuplicateBookError(f"Book with ID '{book.id}' already exists.")
        self._books[book.id] = book

    def add_member(self, member: Member) -> None:
        """
        Register a new member.

        Raises
        ------
        DuplicateMemberError
            If the member ID already exists.
        """
        if member.member_id in self._members:
            raise DuplicateMemberError(f"Member with ID '{member.member_id}' already exists.")
        self._members[member.member_id] = member

    def _get_book(self, book_id: str) -> Book:
        if book_id not in self._books:
            raise BookNotFoundError(f"Book ID '{book_id}' was not found.")
        return self._books[book_id]

    def _get_member(self, member_id: str) -> Member:
        if member_id not in self._members:
            raise MemberNotFoundError(f"Member ID '{member_id}' was not found.")
        return self._members[member_id]

    def borrow_book(self, member_id: str, book_id: str) -> Loan:
        """
        Borrow a book for a given member.

        Raises
        ------
        BookNotFoundError
            If the book does not exist.
        MemberNotFoundError
            If the member does not exist.
        BorrowError
            If borrowing rules are violated.
        """
        member = self._get_member(member_id)
        book = self._get_book(book_id)
        member.borrow_book(book)
        loan = Loan(book=book, member=member, date_borrowed=datetime.now())
        self._loans.append(loan)
        return loan

    def return_book(self, member_id: str, book_id: str) -> None:
        """
        Return a previously borrowed book.

        Raises
        ------
        BookNotFoundError
            If the book does not exist.
        MemberNotFoundError
            If the member does not exist.
        BorrowError
            If the member does not possess the book.
        """
        member = self._get_member(member_id)
        book = self._get_book(book_id)
        member.return_book(book)
        self._loans = [
            loan
            for loan in self._loans
            if not (loan.book.id == book_id and loan.member.member_id == member_id)
        ]

    def list_books(self) -> List[Book]:
        """Return all books in the library."""
        return list(self._books.values())

    def list_members(self) -> List[Member]:
        """Return all members in the library."""
        return list(self._members.values())

    def save_to_file(self, filename: str) -> None:
        """
        Persist the entire library state to a JSON file.

        Parameters
        ----------
        filename:
            Path to the JSON file to write.
        """
        data = {
            "books": [book.to_dict() for book in self._books.values()],
            "members": [member.to_dict() for member in self._members.values()],
            "loans": [loan.to_dict() for loan in self._loans],
        }
        Path(filename).write_text(json.dumps(data, indent=2))

    @classmethod
    def load_from_file(cls, filename: str) -> "Library":
        """
        Load a library from JSON. If the file is missing, returns an empty library.
        """
        path = Path(filename)
        if not path.exists():
            return cls()

        raw = json.loads(path.read_text())
        books: Dict[str, Book] = {}
        for book_data in raw.get("books", []):
            book = book_from_dict(book_data)
            books[book.id] = book

        members: Dict[str, Member] = {}
        # First create members without borrowed books to resolve references cleanly.
        for member_data in raw.get("members", []):
            member = Member(member_id=str(member_data["member_id"]), name=str(member_data["name"]))
            members[member.member_id] = member

        # Attach borrowed books based on IDs.
        for member_data in raw.get("members", []):
            borrowed_ids = member_data.get("borrowed_book_ids", [])
            member = members.get(str(member_data["member_id"]))
            if member is None:
                continue
            for book_id in borrowed_ids:
                book = books.get(str(book_id))
                if book and book not in member._borrowed_books:  # type: ignore[attr-defined]
                    member._borrowed_books.append(book)  # type: ignore[attr-defined]

        loans: List[Loan] = []
        for loan_data in raw.get("loans", []):
            book = books.get(str(loan_data.get("book_id")))
            member = members.get(str(loan_data.get("member_id")))
            if not book or not member:
                continue
            date_str = loan_data.get("date_borrowed")
            date = datetime.fromisoformat(date_str) if date_str else datetime.now()
            loans.append(Loan(book=book, member=member, date_borrowed=date))

        return cls(books=books, members=members, loans=loans)
