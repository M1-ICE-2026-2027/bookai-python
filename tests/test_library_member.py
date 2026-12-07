import pytest

from bookai.book import Book
from bookai.library_member import LibraryMember


@pytest.fixture
def member() -> LibraryMember:
    return LibraryMember("M001", "Ada Lovelace", "ada@example.com")


@pytest.fixture
def book() -> Book:
    return Book("Effective Java", "Joshua Bloch", 2018, "9780134685991")


def test_constructor_sets_all_fields(member: LibraryMember) -> None:
    assert member.member_id() == "M001"
    assert member.name() == "Ada Lovelace"
    assert member.email() == "ada@example.com"
    assert member.borrowed_books() == []


def test_borrow_book(member: LibraryMember, book: Book) -> None:
    member.borrow_book(book)

    assert member.borrowed_books() == [book]
    assert not book.is_available()


def test_borrow_book_twice_is_refused(member: LibraryMember, book: Book) -> None:
    member.borrow_book(book)

    with pytest.raises(ValueError, match="déjà emprunté"):
        member.borrow_book(book)
    assert member.borrowed_books() == [book]


def test_return_book(member: LibraryMember, book: Book) -> None:
    member.borrow_book(book)

    member.return_book(book)

    assert member.borrowed_books() == []
    assert book.is_available()


def test_return_book_not_borrowed_raises(member: LibraryMember, book: Book) -> None:
    with pytest.raises(ValueError, match="not in list"):
        member.return_book(book)


def test_calculator_without_books_is_zero(member: LibraryMember) -> None:
    assert member.calculator() == 0


@pytest.mark.parametrize(
    "email",
    [
        "ada@example.com",
        "jean.dupont@univ-tlse2.fr",
        "first_last+tag@mail.example.co.uk",
        "x@a.io",
    ],
)
def test_valid_emails(email: str) -> None:
    assert LibraryMember.is_valid_email(email)


@pytest.mark.parametrize(
    "email",
    [
        "",
        "plainaddress",
        "@example.com",
        "ada@",
        "ada@example",
        "ada@@example.com",
        "ada@-example.com",
        "ada@example-.com",
        "ada@example..com",
        "ada@.example.com",
        "ada@example.c",
        "ada@example.c0m",
        "ada lovelace@example.com",
        "ada@" + "a" * 64 + ".com",
    ],
)
def test_invalid_emails(email: str) -> None:
    assert not LibraryMember.is_valid_email(email)
