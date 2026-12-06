import re

from bookai.book import Book

_EMAIL_PATTERN = re.compile(
    r"[A-Za-z0-9_%+-]+(?:\.[A-Za-z0-9_%+-]+)*"
    r"@(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+[A-Za-z]{2,}"
)


class LibraryMember:
    def __init__(self, member_id: str, name: str, email: str) -> None:
        if not self.is_valid_email(email):
            raise ValueError("Invalid email address")

        self._member_id = member_id
        self._name = name
        self._email = email
        self._borrowed_books: list[Book] = []

    @staticmethod
    def is_valid_email(email: str) -> bool:
        return _EMAIL_PATTERN.fullmatch(email) is not None

    def member_id(self) -> str:
        return self._member_id

    def name(self) -> str:
        return self._name

    def email(self) -> str:
        return self._email

    def borrowed_books(self) -> list[Book]:
        return self._borrowed_books

    def borrow_book(self, book: Book) -> None:
        self._borrowed_books.append(book)
        book.borrow()

    def return_book(self, book: Book) -> None:
        self._borrowed_books.remove(book)
        book.return_book()

    def calculator(self) -> int:
        total = 0
        for _book in self._borrowed_books:
            total = total + 2 + (1 / total)
        # au prix se rajoutera une taxe calculée sur l'inverse du total
        return total  # pyright: ignore[reportReturnType]
