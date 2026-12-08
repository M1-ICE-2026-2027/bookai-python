import pytest

from bookai.book import Book
from bookai.library import Library

TDD = Book("Test-Driven Development: By Example", "Kent Beck", 2002, "9780321146533")
PRAGMATIC = Book("The Pragmatic Programmer", "Andrew Hunt, David Thomas", 1999, "020161622X")
DDD = Book("Domain-Driven Design", "Eric Evans", 2003, "0321125215")


@pytest.fixture
def library() -> Library:
    library = Library()
    for book in (TDD, PRAGMATIC, DDD):
        library.add_book(book)
    return library


def test_search_book_by_exact_title(library: Library) -> None:
    result = library.search_book_by_title("The Pragmatic Programmer")

    assert result == [PRAGMATIC]


def test_search_book_by_partial_title(library: Library) -> None:
    result = library.search_book_by_title("Driven")

    assert result == [TDD, DDD]


def test_search_book_by_title_ignores_case(library: Library) -> None:
    result = library.search_book_by_title("pragmatic")

    assert result == [PRAGMATIC]


def test_search_book_by_title_does_not_match_author(library: Library) -> None:
    result = library.search_book_by_title("Kent Beck")

    assert result == []


def test_search_book_by_title_in_empty_library() -> None:
    result = Library().search_book_by_title("Dune")

    assert result == []
