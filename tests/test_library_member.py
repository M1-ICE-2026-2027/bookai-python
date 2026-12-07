import pytest

from bookai.book import Book
from bookai.library_member import LibraryMember


@pytest.fixture
def member() -> LibraryMember:
    return LibraryMember("M001", "Ada Lovelace", "ada.lovelace@example.com")


@pytest.fixture
def book() -> Book:
    return Book("Domain-Driven Design", "Eric Evans", 2003, "0321125215")


def test_new_member_keeps_its_attributes(member: LibraryMember) -> None:
    attributes = (member.member_id(), member.name(), member.email())

    assert attributes == ("M001", "Ada Lovelace", "ada.lovelace@example.com")


def test_new_member_has_no_borrowed_books(member: LibraryMember) -> None:
    assert member.borrowed_books() == []


def test_borrow_book_adds_it_to_borrowed_books(member: LibraryMember, book: Book) -> None:
    member.borrow_book(book)

    assert member.borrowed_books() == [book]


def test_borrow_book_makes_it_unavailable(member: LibraryMember, book: Book) -> None:
    member.borrow_book(book)

    assert not book.is_available()


def test_borrow_book_twice_is_refused(member: LibraryMember, book: Book) -> None:
    member.borrow_book(book)

    with pytest.raises(ValueError, match="déjà emprunté"):
        member.borrow_book(book)


def test_return_book_removes_it_from_borrowed_books(member: LibraryMember, book: Book) -> None:
    member.borrow_book(book)

    member.return_book(book)

    assert member.borrowed_books() == []


def test_return_book_makes_it_available(member: LibraryMember, book: Book) -> None:
    member.borrow_book(book)

    member.return_book(book)

    assert book.is_available()


def test_return_book_not_borrowed_raises(member: LibraryMember, book: Book) -> None:
    with pytest.raises(ValueError, match="not in list"):
        member.return_book(book)


def test_calculator_without_books_is_zero(member: LibraryMember) -> None:
    assert member.calculator() == 0


@pytest.mark.xfail(
    raises=ZeroDivisionError,
    strict=True,
    reason="Bug connu : calculator divise par total, qui vaut 0 au premier livre",
)
def test_calculator_with_one_book_costs_two_euros(member: LibraryMember, book: Book) -> None:
    member.borrow_book(book)

    assert member.calculator() == 2
