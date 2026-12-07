import pytest

from bookai.book import Book
from bookai.library_member import LibraryMember


def test_member_initial_values() -> None:
    member = LibraryMember("M001", "Alice Martin", "alice@example.com")

    assert member.member_id() == "M001"
    assert member.name() == "Alice Martin"
    assert member.email() == "alice@example.com"
    assert member.borrowed_books() == []


def test_member_can_borrow_book() -> None:
    member = LibraryMember("M001", "Alice Martin", "alice@example.com")
    book = Book("1984", "George Orwell", 1949, "9780451524935")

    member.borrow_book(book)

    assert member.borrowed_books() == [book]
    assert book.is_available() is False


def test_member_can_return_book() -> None:
    member = LibraryMember("M001", "Alice Martin", "alice@example.com")
    book = Book("Dune", "Frank Herbert", 1965, "9782266320485")
    member.borrow_book(book)

    member.return_book(book)

    assert member.borrowed_books() == []
    assert book.is_available() is True


def test_calculator_with_no_borrowed_books() -> None:
    member = LibraryMember("M001", "Alice Martin", "alice@example.com")

    assert member.calculator() == 0


@pytest.mark.parametrize(
    "email",
    [
        "alice@example.com",
        "alice.martin@example.fr",
        "alice_martin+test@example.org",
    ],
)
def test_valid_email(email: str) -> None:
    assert LibraryMember.email_est_valide(email) is True


@pytest.mark.parametrize(
    "email",
    [
        "alice",
        "@example.com",
        "alice@",
        "alice@invalid",
        "alice..martin@example.com",
        "-alice@example.com",
    ],
)
def test_invalid_email(email: str) -> None:
    assert LibraryMember.email_est_valide(email) is False


@pytest.mark.parametrize("email", ["alice", "alice@invalid", "alice..martin@example.com"])
def test_member_rejects_invalid_email(email: str) -> None:
    with pytest.raises(ValueError, match="Adresse e-mail invalide"):
        LibraryMember("M001", "Alice Martin", email)
