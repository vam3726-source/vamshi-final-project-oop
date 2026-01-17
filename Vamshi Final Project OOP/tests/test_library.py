import json
from pathlib import Path

import pytest

from library import (
    BookNotAvailableError,
    Library,
    Member,
    PhysicalBook,
)


def build_library() -> Library:
    lib = Library()
    lib.add_book(PhysicalBook("b1", "1984", "George Orwell", available_copies=1))
    lib.add_member(Member("m1", "Vamshi"))
    return lib


def test_add_book_and_member():
    lib = build_library()
    assert "b1" in lib.books
    assert "m1" in lib.members


def test_borrow_and_return_physical():
    lib = build_library()
    lib.borrow_book("m1", "b1")
    assert lib.books["b1"].available_copies == 0
    assert len(lib.loans) == 1

    lib.return_book("m1", "b1")
    assert lib.books["b1"].available_copies == 1
    assert len(lib.loans) == 0


def test_borrow_when_unavailable():
    lib = build_library()
    lib.borrow_book("m1", "b1")
    with pytest.raises(BookNotAvailableError):
        # Second member cannot borrow when no copies remain.
        lib.add_member(Member("m2", "Second"))
        lib.borrow_book("m2", "b1")


def test_save_and_load_round_trip(tmp_path: Path):
    lib = build_library()
    lib.borrow_book("m1", "b1")
    file_path = tmp_path / "data.json"
    lib.save_to_file(file_path.as_posix())

    loaded = Library.load_from_file(file_path.as_posix())
    assert "b1" in loaded.books
    assert "m1" in loaded.members
    assert loaded.books["b1"].available_copies == 0
    assert loaded.loans, "Loans should be restored from JSON."

    # Verify JSON is well-formed.
    parsed = json.loads(file_path.read_text())
    assert "books" in parsed and "members" in parsed and "loans" in parsed
