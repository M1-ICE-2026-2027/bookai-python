import pytest

from bookai.book import Book
from bookai.library_member import LibraryMember


@pytest.fixture
def member() -> LibraryMember:
    return LibraryMember("M001", "Alice Martin", "alice@example.com")


@pytest.fixture
def book() -> Book:
    return Book("Dune", "Frank Herbert", 1965, "9780441172719")


def test_member_exposes_its_attributes(member: LibraryMember) -> None:
    assert member.member_id() == "M001"
    assert member.name() == "Alice Martin"
    assert member.email() == "alice@example.com"


def test_new_member_has_no_borrowed_books(member: LibraryMember) -> None:
    assert member.borrowed_books() == []


def test_borrow_book_adds_it_and_makes_it_unavailable(member: LibraryMember, book: Book) -> None:
    member.borrow_book(book)

    assert member.borrowed_books() == [book]
    assert not book.is_available()


def test_borrow_several_books(member: LibraryMember, book: Book) -> None:
    other = Book("Foundation", "Isaac Asimov", 1951, "9780553293357")

    member.borrow_book(book)
    member.borrow_book(other)

    assert member.borrowed_books() == [book, other]


def test_return_book_removes_it_and_makes_it_available(member: LibraryMember, book: Book) -> None:
    member.borrow_book(book)

    member.return_book(book)

    assert member.borrowed_books() == []
    assert book.is_available()


def test_return_book_not_borrowed_raises(member: LibraryMember, book: Book) -> None:
    with pytest.raises(ValueError, match=r"not in list"):
        member.return_book(book)


def test_calculator_without_borrowed_books_returns_zero(member: LibraryMember) -> None:
    assert member.calculator() == 0


@pytest.mark.parametrize(
    "email",
    [
        "alice@example.com",
        "alice.martin@example.com",
        "alice+biblio@mail.example.fr",
        "a_b-c%d@sous-domaine.example.org",
    ],
)
def test_is_valid_email_accepts(email: str) -> None:
    assert LibraryMember.is_valid_email(email)


@pytest.mark.parametrize(
    "email",
    [
        "",
        "alice",
        "alice@",
        "@example.com",
        "alice@example",
        "alice@example.c",
        "alice@@example.com",
        "alice example@example.com",
        "alice@-example.com",
        "alice@example-.com",
        "alice@example..com",
        "alice@example.com\n",
    ],
)
def test_is_valid_email_rejects(email: str) -> None:
    assert not LibraryMember.is_valid_email(email)
