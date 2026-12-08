from bookai.book import Book
from bookai.library_member import LibraryMember


class Library:
    def __init__(self) -> None:
        self._books: list[Book] = []
        self._members: list[LibraryMember] = []

    def add_book(self, book: Book) -> None:
        self._books.append(book)

    def add_member(self, member: LibraryMember) -> None:
        self._members.append(member)

    def books(self) -> list[Book]:
        return self._books

    def members(self) -> list[LibraryMember]:
        return self._members

    def search_book_by_title(self, title: str) -> list[Book]:
        """Renvoie les livres dont le titre contient `title`, sans tenir compte des majuscules."""
        searched = title.casefold()
        return [book for book in self._books if searched in book.title().casefold()]
