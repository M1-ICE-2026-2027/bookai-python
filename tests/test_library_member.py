import pytest

from bookai.book import Book
from bookai.library_member import LibraryMember


@pytest.fixture
def member() -> LibraryMember:
    return LibraryMember("M001", "Jean Dupont", "jean.dupont@gmail.com")


@pytest.fixture
def book() -> Book:
    return Book("Test-Driven Development", "Kent Beck", 2002, "9780321146533")


def test_member_attributes(member: LibraryMember) -> None:
    assert member.member_id() == "M001"
    assert member.name() == "Jean Dupont"
    assert member.email() == "jean.dupont@gmail.com"


def test_new_member_has_no_book(member: LibraryMember) -> None:
    assert member.borrowed_books() == []


def test_borrow_book_adds_the_book(member: LibraryMember, book: Book) -> None:
    member.borrow_book(book)

    assert member.borrowed_books() == [book]


def test_borrow_book_marks_it_unavailable(member: LibraryMember, book: Book) -> None:
    member.borrow_book(book)

    assert not book.is_available()


def test_borrow_same_book_twice_raises(member: LibraryMember, book: Book) -> None:
    member.borrow_book(book)

    with pytest.raises(ValueError, match="déjà emprunté"):
        member.borrow_book(book)


def test_borrow_book_taken_by_another_member_raises(book: Book) -> None:
    first = LibraryMember("M001", "Jean Dupont", "jean.dupont@gmail.com")
    second = LibraryMember("M002", "Marie Martin", "marie.martin@orange.fr")
    first.borrow_book(book)

    with pytest.raises(ValueError, match="déjà emprunté"):
        second.borrow_book(book)

    assert second.borrowed_books() == []


def test_return_book_removes_the_book(member: LibraryMember, book: Book) -> None:
    member.borrow_book(book)

    member.return_book(book)

    assert member.borrowed_books() == []


def test_return_book_marks_it_available_again(member: LibraryMember, book: Book) -> None:
    member.borrow_book(book)

    member.return_book(book)

    assert book.is_available()


def test_return_book_not_borrowed_raises(member: LibraryMember, book: Book) -> None:
    with pytest.raises(ValueError, match="n'est pas emprunté"):
        member.return_book(book)


def test_price_without_book(member: LibraryMember) -> None:
    assert member.calculator() == 0.0


def test_price_with_one_book(member: LibraryMember, book: Book) -> None:
    member.borrow_book(book)

    assert member.calculator() == pytest.approx(2.5)


def test_price_with_two_books(member: LibraryMember) -> None:
    member.borrow_book(Book("Refactoring", "Martin Fowler", 1999, "9780201485677"))
    member.borrow_book(Book("Domain Driven Design", "Eric Evans", 2003, "0321125215"))

    assert member.calculator() == pytest.approx(4.25)


@pytest.mark.parametrize(
    "email",
    [
        "jean.dupont@gmail.com",
        "alice@ut2j.fr",
        "marie-claire.martin@orange.fr",
        "j_dupont+biblio@mail.univ-tlse2.fr",
        "Paul.Durand@Free.FR",
        "contact%biblio@ut2j.fr",
    ],
)
def test_valid_email(email: str) -> None:
    member = LibraryMember("M001", "Jean Dupont", email)

    assert member.is_valid_email()


@pytest.mark.parametrize(
    "email",
    [
        "",
        "jean.dupont",
        "@gmail.com",
        "jean.dupont@",
        "jean.dupont@gmail",
        "jean.dupont@gmail.c",
        "jean.dupont@-gmail.com",
        "jean.dupont@gmail-.com",
        "jean.dupont@gm ail.com",
        "jean dupont@gmail.com",
        "jean@@gmail.com",
        "jean.dupont@gmail..com",
    ],
)
def test_invalid_email(email: str) -> None:
    member = LibraryMember("M001", "Jean Dupont", email)

    assert not member.is_valid_email()
