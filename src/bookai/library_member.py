import re

from bookai.book import Book

_EMAIL_ATOM = r"[A-Za-z0-9_%+\-]+"
_DOMAIN_LABEL = r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?"
_EMAIL_PATTERN = re.compile(
    rf"{_EMAIL_ATOM}(?:\.{_EMAIL_ATOM})*@(?:{_DOMAIN_LABEL}\.)+[A-Za-z]{{2,63}}"
)


class LibraryMember:
    def __init__(self, member_id: str, name: str, email: str) -> None:
        self._member_id = member_id
        self._name = name
        self._email = email
        self._borrowed_books: list[Book] = []

    def member_id(self) -> str:
        return self._member_id

    def name(self) -> str:
        return self._name

    def email(self) -> str:
        return self._email

    def is_valid_email(self) -> bool:
        """Check common ASCII e-mail syntax; do not check mailbox existence."""
        if len(self._email) > 254:
            return False
        local_part, _, _ = self._email.partition("@")
        return len(local_part) <= 64 and _EMAIL_PATTERN.fullmatch(self._email) is not None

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
