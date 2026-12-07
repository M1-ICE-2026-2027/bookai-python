import re

from bookai.book import Book

# Partie locale (avant @) : lettres, chiffres et . _ % + - ; pas de point
# au début, à la fin, ni deux points de suite ; 64 caractères au plus.
_LOCAL_PART = r"(?=.{1,64}@)[A-Za-z0-9_%+-]+(?:\.[A-Za-z0-9_%+-]+)*"
# Label de domaine : 1 à 63 caractères, lettres, chiffres et tirets,
# sans tiret au début ni à la fin.
_DOMAIN_LABEL = r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?"
# Extension (TLD) : au moins 2 lettres.
_TLD = r"[A-Za-z]{2,63}"
# Nom de domaine complet : 253 caractères au plus, au moins un point.
_DOMAIN = rf"(?=.{{1,253}}$)(?:{_DOMAIN_LABEL}\.)+{_TLD}"
EMAIL_PATTERN = re.compile(rf"{_LOCAL_PART}@{_DOMAIN}")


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

    @staticmethod
    def is_valid_email(email: str) -> bool:
        return EMAIL_PATTERN.fullmatch(email) is not None

    def borrowed_books(self) -> list[Book]:
        return self._borrowed_books

    def borrow_book(self, book: Book) -> None:
        if not book.is_available():
            raise ValueError(f"Le livre « {book.title()} » est déjà emprunté")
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
