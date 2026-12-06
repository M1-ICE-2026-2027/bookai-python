import re

from bookai.book import Book

EMAIL_PATTERN = re.compile(
    r"^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+"
    r"@[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?"
    r"(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)*"
    r"\.[A-Za-z]{2,}$"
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
        if EMAIL_PATTERN.fullmatch(self._email) is None:
            return False

        local_part, domain = self._email.rsplit("@", maxsplit=1)
        if len(local_part) > 64 or len(domain) > 253:
            return False
        if local_part.startswith(".") or local_part.endswith("."):
            return False
        if ".." in self._email:
            return False

        return all(
            0 < len(label) <= 63 and not label.startswith("-") and not label.endswith("-")
            for label in domain.split(".")
        )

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
