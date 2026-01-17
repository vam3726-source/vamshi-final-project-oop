"""
Console menu entry point for the Smart Library Management System.
"""

from __future__ import annotations

from pathlib import Path

from library import (
    BookNotAvailableError,
    BookNotFoundError,
    BorrowError,
    DuplicateBookError,
    DuplicateMemberError,
    EBook,
    Library,
    MemberNotFoundError,
    PhysicalBook,
)

DATA_FILE = "data.json"


def prompt_book() -> PhysicalBook | EBook:
    """Collect book details from the console and build the correct Book subclass."""
    book_type = input("Is this a physical book or ebook? (p/e): ").strip().lower()
    book_id = input("Enter book ID: ").strip()
    title = input("Enter title: ").strip()
    author = input("Enter author: ").strip()

    if book_type == "p":
        copies_str = input("Available copies: ").strip()
        copies = int(copies_str) if copies_str.isdigit() else 1
        return PhysicalBook(book_id=book_id, title=title, author=author, available_copies=copies)

    file_size_str = input("File size in MB: ").strip()
    try:
        size = float(file_size_str)
    except ValueError:
        size = 0.0
    return EBook(book_id=book_id, title=title, author=author, file_size_mb=size)


def prompt_member() -> tuple[str, str]:
    """Collect member details."""
    member_id = input("Enter member ID: ").strip()
    name = input("Enter member name: ").strip()
    return member_id, name


def display_menu() -> None:
    """Print menu options."""
    print("\n--- Smart Library Menu ---")
    print("1) Add book")
    print("2) Add member")
    print("3) Borrow book")
    print("4) Return book")
    print("5) List books")
    print("6) List members")
    print("7) Save library")
    print("8) Load library")
    print("9) Exit")


def main() -> None:
    """Launch the interactive console menu."""
    library = Library.load_from_file(DATA_FILE)
    if Path(DATA_FILE).exists():
        print(f"Loaded library data from '{DATA_FILE}'.")
    else:
        print("Starting with a fresh library (no data file found).")

    while True:
        display_menu()
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                book = prompt_book()
                library.add_book(book)
                print(f"Added book: {book}")
            elif choice == "2":
                member_id, name = prompt_member()
                library.add_member(member=LibraryMember(member_id, name))
                print(f"Added member: {member_id} - {name}")
            elif choice == "3":
                member_id = input("Member ID: ").strip()
                book_id = input("Book ID: ").strip()
                loan = library.borrow_book(member_id, book_id)
                print(f"Borrowed successfully on {loan.date_borrowed.date()}.")
            elif choice == "4":
                member_id = input("Member ID: ").strip()
                book_id = input("Book ID: ").strip()
                library.return_book(member_id, book_id)
                print("Book returned.")
            elif choice == "5":
                print("\nBooks:")
                for book in library.list_books():
                    print(f"- {book}")
            elif choice == "6":
                print("\nMembers:")
                for member in library.list_members():
                    print(f"- {member}")
            elif choice == "7":
                library.save_to_file(DATA_FILE)
                print(f"Saved library to '{DATA_FILE}'.")
            elif choice == "8":
                library = Library.load_from_file(DATA_FILE)
                print(f"Reloaded data from '{DATA_FILE}'.")
            elif choice == "9":
                print("Goodbye!")
                break
            else:
                print("Invalid option. Please choose 1-9.")
        except (
            BookNotAvailableError,
            BookNotFoundError,
            MemberNotFoundError,
            BorrowError,
            DuplicateBookError,
            DuplicateMemberError,
            ValueError,
        ) as exc:
            print(f"Error: {exc}")


# Avoid circular import typing issue.
from library.member import Member as LibraryMember


if __name__ == "__main__":
    main()
