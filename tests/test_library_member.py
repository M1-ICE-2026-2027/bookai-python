import pytest

from bookai.book import Book
from bookai.library_member import LibraryMember


def test_new_member_exposes_its_details_and_has_no_borrowed_books() -> None:
    member = LibraryMember("M01", "Guillaume", "guillaume@example.org")

    assert member.member_id() == "M01"
    assert member.name() == "Guillaume"
    assert member.email() == "guillaume@example.org"
    assert member.borrowed_books() == []
    assert member.calculator() == 0


def test_member_can_borrow_and_return_a_book() -> None:
    member = LibraryMember("M01", "Guillaume", "guillaume@example.org")
    book = Book("Domain-Driven Design", "Eric Evans", 2003, "0321125215")

    member.borrow_book(book)
    assert member.borrowed_books() == [book]
    assert not book.is_available()

    member.return_book(book)
    assert member.borrowed_books() == []
    assert book.is_available()


@pytest.mark.parametrize("email", ["a@example.fr", "Alae.Ddine+tp@sub.example-site.org"])
def test_accepts_valid_email(email: str) -> None:
    assert LibraryMember.is_valid_email(email)
    assert LibraryMember("M01", "Alae", email).email() == email


@pytest.mark.parametrize(
    "email",
    [
        "alae.example.fr",
        "alae@example",
        "@example.fr",
        "alae..ddine@example.fr",
        "alae@-example.fr",
        "alae@example-.fr",
        "alae@example..fr",
        "alae@example.fr\n",
    ],
)
def test_rejects_invalid_email(email: str) -> None:
    assert not LibraryMember.is_valid_email(email)
    with pytest.raises(ValueError, match="Invalid email address"):
        LibraryMember("M01", "Alae", email)
