import pytest

from bookai.book import Book
from bookai.library import Library
from bookai.library_member import LibraryMember


def test_library_starts_with_empty_lists() -> None:
    library = Library()

    assert library.books() == []
    assert library.members() == []


def test_library_can_add_book() -> None:
    library = Library()
    book = Book("1984", "George Orwell", 1949, "9780451524935")

    library.add_book(book)

    assert library.books() == [book]


def test_library_can_add_member() -> None:
    library = Library()
    member = LibraryMember("M001", "Alice Martin", "alice@example.com")

    library.add_member(member)

    assert library.members() == [member]


@pytest.mark.parametrize("search", ["Petit", "petit prince", "  Petit  "])
def test_search_book_by_title_finds_matching_book(search: str) -> None:
    library = Library()
    book = Book("Le Petit Prince", "Antoine de Saint-Exupéry", 1943, "9782070612758")
    library.add_book(book)

    results = library.search_book_by_title(search)

    assert results == [book]


@pytest.mark.parametrize("search", ["Dune", "Effective Java", "Livre absent"])
def test_search_book_by_title_returns_empty_list_when_no_match(search: str) -> None:
    library = Library()
    book = Book("1984", "George Orwell", 1949, "9780451524935")
    library.add_book(book)

    results = library.search_book_by_title(search)

    assert results == []
