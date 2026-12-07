import pytest

from bookai.book import Book
from bookai.library_member import LibraryMember


@pytest.fixture
def member() -> LibraryMember:
    return LibraryMember("M1", "Camille", "camille@example.org")


def test_new_member(member: LibraryMember) -> None:
    assert (member.member_id(), member.name(), member.email()) == (
        "M1",
        "Camille",
        "camille@example.org",
    )
    assert member.borrowed_books() == []
    assert member.calculator() == 0


def test_borrow_and_return_update_member_and_book(member: LibraryMember, book: Book) -> None:
    member.borrow_book(book)
    assert member.borrowed_books() == [book]
    assert not book.is_available()
    member.return_book(book)
    assert member.borrowed_books() == []
    assert book.is_available()


@pytest.mark.parametrize("email", ["camille@example.org", "c.dupont+livres@ma-biblio.univ.fr"])
def test_accepts_common_email_addresses(email: str) -> None:
    assert LibraryMember.is_valid_email(email)


@pytest.mark.parametrize(
    "email",
    [
        "",
        "camille",
        "c@@example.org",
        ".c@example.org",
        "c..d@example.org",
        "c@localhost",
        "c@-example.org",
        "c@example-.org",
        "c@example..org",
        "c@example.org\n",
        "a" * 65 + "@example.org",
        "c@" + "a" * 64 + ".org",
        "c@" + ("a" * 63 + ".") * 4 + "org",
    ],
)
def test_rejects_malformed_email_addresses(email: str) -> None:
    assert not LibraryMember.is_valid_email(email)
