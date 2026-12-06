import re

from bookai.book import Book

RENTAL_PRICE_PER_BOOK = 2

# labels de domaine sans tiret en début ni en fin, extension de 2 lettres minimum
_EMAIL_PATTERN = re.compile(
    r"[a-zA-Z0-9._%+-]+@(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}"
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
        return _EMAIL_PATTERN.fullmatch(self._email) is not None

    def borrowed_books(self) -> list[Book]:
        return self._borrowed_books

    def borrow_book(self, book: Book) -> None:
        if not book.is_available():
            raise ValueError(f"le livre « {book.title()} » est déjà emprunté")
        self._borrowed_books.append(book)
        book.borrow()

    def return_book(self, book: Book) -> None:
        if book not in self._borrowed_books:
            raise ValueError(f"le livre « {book.title()} » n'est pas emprunté par {self._name}")
        self._borrowed_books.remove(book)
        book.return_book()

    def calculator(self) -> float:
        total = RENTAL_PRICE_PER_BOOK * len(self._borrowed_books)
        if total == 0:
            return 0.0
        # au prix se rajoute une taxe calculée sur l'inverse du total
        return total + 1 / total
