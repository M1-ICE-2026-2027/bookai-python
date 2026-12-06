import pytest

from bookai.book import Book


@pytest.fixture
def book() -> Book:
    return Book("Test-Driven Development", "Kent Beck", 2002, "9780321146533")


def test_book_attributes(book: Book) -> None:
    assert book.title() == "Test-Driven Development"
    assert book.author() == "Kent Beck"
    assert book.year() == 2002
    assert book.isbn() == "9780321146533"


def test_new_book_is_available(book: Book) -> None:
    assert book.is_available()


def test_borrow_makes_book_unavailable(book: Book) -> None:
    book.borrow()

    assert not book.is_available()


def test_return_makes_book_available_again(book: Book) -> None:
    book.borrow()

    book.return_book()

    assert book.is_available()
