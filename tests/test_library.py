import pytest

from bookai.book import Book
from bookai.library import Library
from bookai.library_member import LibraryMember

TDD = Book(
    title="Test-Driven Development: By Example",
    author="Kent Beck",
    year=2002,
    isbn="9780321146533",
)
PRAGMATIC = Book(
    title="The Pragmatic Programmer",
    author="Andrew Hunt, David Thomas",
    year=1999,
    isbn="020161622X",
)
DDD = Book(
    title="Domain-Driven Design",
    author="Eric Evans",
    year=2003,
    isbn="0321125215",
)


@pytest.fixture
def library() -> Library:
    library = Library()
    for book in (TDD, PRAGMATIC, DDD):
        library.add_book(book)
    return library


def test_new_library_is_empty() -> None:
    library = Library()

    assert (library.books(), library.members()) == ([], [])


def test_add_book_stores_it(library: Library) -> None:
    assert library.books() == [TDD, PRAGMATIC, DDD]


def test_add_member_stores_it() -> None:
    library = Library()
    member = LibraryMember("M001", "Ada Lovelace", "ada.lovelace@example.com")

    library.add_member(member)

    assert library.members() == [member]


def test_search_by_exact_title_finds_the_book(library: Library) -> None:
    result = library.search_book_by_title("The Pragmatic Programmer")

    assert result == [PRAGMATIC]


def test_search_by_part_of_title_finds_all_matching_books(library: Library) -> None:
    result = library.search_book_by_title("Driven")

    assert result == [TDD, DDD]


def test_search_by_title_ignores_case(library: Library) -> None:
    result = library.search_book_by_title("domain-driven design")

    assert result == [DDD]


def test_search_by_author_name_finds_nothing(library: Library) -> None:
    result = library.search_book_by_title("Kent Beck")

    assert result == []


def test_search_in_empty_library_finds_nothing() -> None:
    result = Library().search_book_by_title("Domain-Driven Design")

    assert result == []
