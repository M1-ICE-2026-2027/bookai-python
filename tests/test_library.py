import pytest

from bookai.book import Book
from bookai.library import Library
from bookai.library_member import LibraryMember

CLEAN_CODE = Book("Clean Code", "Robert C. Martin", 2008, "9780132350884")
CLEAN_ARCHITECTURE = Book("Clean Architecture", "Robert C. Martin", 2017, "9780134494166")
EFFECTIVE_JAVA = Book("Effective Java", "Joshua Bloch", 2018, "9780134685991")


@pytest.fixture
def library() -> Library:
    library = Library()
    for book in (CLEAN_CODE, CLEAN_ARCHITECTURE, EFFECTIVE_JAVA):
        library.add_book(book)
    return library


def test_add_member() -> None:
    library = Library()
    member = LibraryMember("M001", "Ada Lovelace", "ada@example.com")

    library.add_member(member)

    assert library.members() == [member]


def test_add_book(library: Library) -> None:
    assert library.books() == [CLEAN_CODE, CLEAN_ARCHITECTURE, EFFECTIVE_JAVA]


def test_search_exact_title(library: Library) -> None:
    assert library.search_book_by_title("Effective Java") == [EFFECTIVE_JAVA]


def test_search_is_case_insensitive(library: Library) -> None:
    assert library.search_book_by_title("effective java") == [EFFECTIVE_JAVA]


def test_search_partial_title_returns_all_matches(library: Library) -> None:
    assert library.search_book_by_title("clean") == [CLEAN_CODE, CLEAN_ARCHITECTURE]


def test_search_by_author_does_not_match(library: Library) -> None:
    assert library.search_book_by_title("Joshua Bloch") == []


def test_search_unknown_title(library: Library) -> None:
    assert library.search_book_by_title("Refactoring") == []


def test_search_in_empty_library() -> None:
    assert Library().search_book_by_title("Clean Code") == []
