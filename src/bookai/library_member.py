import re

from bookai.book import Book


class LibraryMember:
    LOCAL_PATTERN = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9._%+-]*[A-Za-z0-9])?")
    DOMAIN_LABEL_PATTERN = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?$")

    def __init__(self, member_id: str, name: str, email: str) -> None:
        if not LibraryMember.email_est_valide(email):
            raise ValueError("Adresse e-mail invalide")

        self._member_id = member_id
        self._name = name
        self._email = email
        self._borrowed_books: list[Book] = []

    @staticmethod
    def email_est_valide(email: str) -> bool:
        if len(email) > 254 or email.count("@") != 1:
            return False

        local, domain = email.rsplit("@", 1)

        if len(local) > 64 or ".." in local:
            return False
        if LibraryMember.LOCAL_PATTERN.fullmatch(local) is None:
            return False

        labels = domain.split(".")
        if len(labels) < 2:
            return False

        return all(
            1 <= len(label) <= 63
            and LibraryMember.DOMAIN_LABEL_PATTERN.fullmatch(label) is not None
            for label in labels
        )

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
