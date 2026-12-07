import re

from bookai.book import Book

_EMAIL_LOCAL_PART_RE = re.compile(
    r"[A-Za-z0-9!#$%&'*+/=?^_`{|}~-]+"
    r"(?:\.[A-Za-z0-9!#$%&'*+/=?^_`{|}~-]+)*"
)
_DOMAIN_LABEL_RE = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?")
_ALPHABETIC_TLD_RE = re.compile(r"[A-Za-z]{2,63}")


def _is_valid_email(email: object) -> bool:
    if not isinstance(email, str) or len(email) > 254:
        return False

    local_part, separator, domain = email.rpartition("@")
    if (
        not separator
        or len(local_part) > 64
        or _EMAIL_LOCAL_PART_RE.fullmatch(local_part) is None
        or len(domain) > 253
    ):
        return False

    labels = domain.split(".")
    if len(labels) < 2 or any(_DOMAIN_LABEL_RE.fullmatch(label) is None for label in labels):
        return False

    top_level_domain = labels[-1]
    return _ALPHABETIC_TLD_RE.fullmatch(top_level_domain) is not None or (
        top_level_domain.lower().startswith("xn--") and len(top_level_domain) > 4
    )


class LibraryMember:
    def __init__(self, member_id: str, name: str, email: str) -> None:
        if not _is_valid_email(email):
            raise ValueError("email must be a valid email address")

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
