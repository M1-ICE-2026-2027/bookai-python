
from bookai.book import Book
from bookai.library_member import LibraryMember


def test_member_metadata_and_initial_borrowed_books() -> None:
    member = LibraryMember("member-1", "Ada Lovelace", "ada@example.com")

    assert member.member_id() == "member-1"
    assert member.name() == "Ada Lovelace"
    assert member.email() == "ada@example.com"
    assert member.borrowed_books() == []


def test_borrow_book_tracks_book_and_marks_it_unavailable() -> None:
    member = LibraryMember("member-1", "Ada Lovelace", "ada@example.com")
    book = Book("The Great Gatsby", "F. Scott Fitzgerald", 1925, "978-0-7432-7356-5")

    member.borrow_book(book)

    assert member.borrowed_books() == [book]
    assert not book.is_available()


def test_return_book_removes_it_and_marks_it_available() -> None:
    member = LibraryMember("member-1", "Ada Lovelace", "ada@example.com")
    book = Book("The Great Gatsby", "F. Scott Fitzgerald", 1925, "978-0-7432-7356-5")
    member.borrow_book(book)

    member.return_book(book)

    assert member.borrowed_books() == []
    assert book.is_available()


def test_calculator_returns_zero_without_borrowed_books() -> None:
    member = LibraryMember("member-1", "Ada Lovelace", "ada@example.com")

    assert member.calculator() == 0
