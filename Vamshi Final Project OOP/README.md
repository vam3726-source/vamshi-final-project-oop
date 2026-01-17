# Smart Library Management System

Simple OOP-driven console app built by Vamshi to manage books, members, and loans. It demonstrates encapsulation, inheritance, composition, error handling, JSON persistence, and a lightweight CLI.

## How to Run
1. Ensure Python 3.11+ is installed.
2. From the project root, install pytest if you want to run tests:
   ```bash
   pip install pytest
   ```
3. Start the console menu:
   ```bash
   python main.py
   ```

## Menu Options
- Add book (physical or ebook)
- Add member
- Borrow book
- Return book
- List books
- List members
- Save library to `data.json`
- Load library from `data.json`
- Exit

## Data Persistence
- State is saved to `data.json` using the `Library.save_to_file` method.
- Load existing data automatically via `Library.load_from_file`.

## Running Tests (optional)
```bash
pytest
```
Tests cover adding books/members, borrow/return flows, availability errors, and JSON round-tripping.
