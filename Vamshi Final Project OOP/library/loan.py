"""
Loan model capturing a successful borrowing event.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Dict

from .book import Book
from .member import Member


@dataclass
class Loan:
    """
    Represents a borrowing event between a member and a book.
    """

    book: Book
    member: Member
    date_borrowed: datetime

    def to_dict(self) -> Dict[str, object]:
        """Serialize the loan for JSON storage."""
        return {
            "book_id": self.book.id,
            "member_id": self.member.member_id,
            "date_borrowed": self.date_borrowed.isoformat(),
        }

    def __str__(self) -> str:
        date_str = self.date_borrowed.strftime("%Y-%m-%d")
        return f"Loan<{self.book.id}->{self.member.member_id} on {date_str}>"
