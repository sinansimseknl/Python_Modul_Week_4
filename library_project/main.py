from __future__ import annotations

import json
from pathlib import Path


DATA_FILE = Path(__file__).with_name("library_data.json")


class Book:
    def __init__(self, book_id: str, title: str, author: str, borrowed_by: str | None = None) -> None:
        self.book_id = book_id
        self.title = title
        self.author = author
        self.borrowed_by = borrowed_by

    @property
    def book_type(self) -> str:
        return "Book"

    def to_dict(self) -> dict:
        return {
            "type": self.book_type,
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "borrowed_by": self.borrowed_by,
        }

    @classmethod
    def from_dict(cls, data: dict) -> Book:
        book_type = data.get("type", "Book")
        if book_type == "Novel":
            return Novel(
                data["book_id"],
                data["title"],
                data["author"],
                data.get("genre", "General"),
                data.get("borrowed_by"),
            )
        if book_type == "Magazine":
            return Magazine(
                data["book_id"],
                data["title"],
                data["author"],
                int(data.get("issue", 1)),
                data.get("borrowed_by"),
            )
        return cls(
            data["book_id"],
            data["title"],
            data["author"],
            data.get("borrowed_by"),
        )

    def __str__(self) -> str:
        status = f"Borrowed by {self.borrowed_by}" if self.borrowed_by else "Available"
        return f"[{self.book_type}] {self.book_id} - {self.title} ({self.author}) | {status}"


class Novel(Book):
    def __init__(
        self,
        book_id: str,
        title: str,
        author: str,
        genre: str = "General",
        borrowed_by: str | None = None,
    ) -> None:
        super().__init__(book_id, title, author, borrowed_by)
        self.genre = genre

    @property
    def book_type(self) -> str:
        return "Novel"

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["genre"] = self.genre
        return data

    def __str__(self) -> str:
        return f"{super().__str__()} | Genre: {self.genre}"


class Magazine(Book):
    def __init__(
        self,
        book_id: str,
        title: str,
        author: str,
        issue: int = 1,
        borrowed_by: str | None = None,
    ) -> None:
        super().__init__(book_id, title, author, borrowed_by)
        self.issue = issue

    @property
    def book_type(self) -> str:
        return "Magazine"

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["issue"] = self.issue
        return data

    def __str__(self) -> str:
        return f"{super().__str__()} | Issue #{self.issue}"


class User:
    def __init__(self, username: str, borrowed_books: list[str] | None = None) -> None:
        self.username = username
        self.borrowed_books: list[str] = list(borrowed_books) if borrowed_books else []

    def to_dict(self) -> dict:
        return {
            "username": self.username,
            "borrowed_books": list(self.borrowed_books),
        }

    @classmethod
    def from_dict(cls, data: dict) -> User:
        return cls(
            username=data["username"],
            borrowed_books=data.get("borrowed_books", []),
        )


class Library:
    def __init__(self, data_file: Path = DATA_FILE) -> None:
        self.data_file = data_file
        self.books: dict[str, Book] = {}
        self.users: dict[str, User] = {}
        self.load_from_json()

    def register_user(self, username: str) -> None:
        if username not in self.users:
            self.users[username] = User(username)

    def add_book(self, book: Book) -> None:
        self.books[book.book_id] = book

    def list_books(self) -> None:
        if not self.books:
            print("No books in library.")
            return
        for book in self.books.values():
            print(book)

    def borrow_book(self, username: str, book_id: str) -> None:
        self.register_user(username)
        book = self.books.get(book_id)
        if not book:
            print("Book not found.")
            return
        if book.borrowed_by is not None:
            print(f"Already borrowed by {book.borrowed_by}.")
            return
        book.borrowed_by = username
        self.users[username].borrowed_books.append(book_id)
        print(f"{username} borrowed '{book.title}'.")

    def return_book(self, username: str, book_id: str) -> None:
        book = self.books.get(book_id)
        if not book:
            print("Book not found.")
            return
        if book.borrowed_by != username:
            print("This book is not borrowed by this user.")
            return
        book.borrowed_by = None
        user = self.users.get(username)
        if user and book_id in user.borrowed_books:
            user.borrowed_books.remove(book_id)
        print(f"{username} returned '{book.title}'.")

    def save_to_json(self) -> None:
        payload = {
            "books": [book.to_dict() for book in self.books.values()],
            "users": [user.to_dict() for user in self.users.values()],
        }
        self.data_file.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    def load_from_json(self) -> None:
        if not self.data_file.exists():
            return
        try:
            payload = json.loads(self.data_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"Warning: could not load JSON ({exc}). Starting fresh.")
            return

        self.books = {}
        for item in payload.get("books", []):
            book = Book.from_dict(item)
            self.books[book.book_id] = book

        self.users = {}
        for item in payload.get("users", []):
            user = User.from_dict(item)
            self.users[user.username] = user


def menu() -> None:
    library = Library()

    while True:
        print("\n=== Library Management System ===")
        print("1. List books")
        print("2. Add novel")
        print("3. Add magazine")
        print("4. Borrow book")
        print("5. Return book")
        print("6. Save & Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            library.list_books()
        elif choice == "2":
            book_id = input("ID: ").strip()
            title = input("Title: ").strip()
            author = input("Author: ").strip()
            genre = input("Genre: ").strip() or "General"
            library.add_book(Novel(book_id, title, author, genre))
            print("Novel added.")
        elif choice == "3":
            book_id = input("ID: ").strip()
            title = input("Title: ").strip()
            author = input("Author: ").strip()
            try:
                issue = int(input("Issue number: ").strip())
            except ValueError:
                print("Invalid issue number.")
                continue
            library.add_book(Magazine(book_id, title, author, issue))
            print("Magazine added.")
        elif choice == "4":
            user = input("Username: ").strip()
            book_id = input("Book ID: ").strip()
            library.borrow_book(user, book_id)
        elif choice == "5":
            user = input("Username: ").strip()
            book_id = input("Book ID: ").strip()
            library.return_book(user, book_id)
        elif choice == "6":
            library.save_to_json()
            print(f"Saved to {library.data_file.name}. Bye!")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    menu()