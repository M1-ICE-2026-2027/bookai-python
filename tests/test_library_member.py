import pytest

from bookai.book import Book
from bookai.library_member import LibraryMember


def test_member_exposes_its_details_and_starts_without_books() -> None:
    member = LibraryMember("m-1", "Camille", "camille@example.org")

    assert (member.member_id(), member.name(), member.email()) == (
        "m-1",
        "Camille",
        "camille@example.org",
    )
    assert member.borrowed_books() == []


def test_borrow_records_the_book_and_makes_it_unavailable() -> None:
    member = LibraryMember("m-1", "Camille", "camille@example.org")
    book = Book("Domain-Driven Design", "Eric Evans", 2003, "0321125215")

    member.borrow_book(book)

    assert member.borrowed_books() == [book]
    assert not book.is_available()


def test_return_updates_only_the_returned_book() -> None:
    member = LibraryMember("m-1", "Camille", "camille@example.org")
    first = Book("Domain-Driven Design", "Eric Evans", 2003, "0321125215")
    second = Book("Test Driven Development", "Kent Beck", 2002, "9780321146533")
    member.borrow_book(first)
    member.borrow_book(second)

    member.return_book(first)

    assert member.borrowed_books() == [second]
    assert first.is_available()
    assert not second.is_available()


def test_calculator_returns_zero_without_loans() -> None:
    member = LibraryMember("m-1", "Camille", "camille@example.org")

    assert member.calculator() == 0


@pytest.mark.parametrize(
    "email",
    ["camille@example.org", "Camille.Dupont+tp@library.example.org", "c_a@bib-31.fr"],
)
def test_valid_email_formats(email: str) -> None:
    assert LibraryMember("m-1", "Camille", email).is_valid_email()


@pytest.mark.parametrize(
    "email",
    [
        "",
        "camille.example.org",
        "camille@example",
        "camille@-example.org",
        "camille@example-.org",
        "camille@example..org",
        "camille..dupont@example.org",
        ".camille@example.org",
        "camille.@example.org",
        "camille@example.org\n",
        f"{'a' * 65}@example.org",
        f"camille@{'b' * 64}.org",
        "camille@" + ("b" * 63 + ".") * 4 + "org",
    ],
)
def test_invalid_email_formats(email: str) -> None:
    assert not LibraryMember("m-1", "Camille", email).is_valid_email()
