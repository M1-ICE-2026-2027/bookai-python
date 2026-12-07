import pytest

from bookai.book import Book


@pytest.fixture
def book() -> Book:
    return Book("Test-Driven Development", "Kent Beck", 2002, "9780321146533")


def test_new_book_keeps_its_attributes(book: Book) -> None:
    attributes = (book.title(), book.author(), book.year(), book.isbn())

    assert attributes == ("Test-Driven Development", "Kent Beck", 2002, "9780321146533")


def test_new_book_is_available(book: Book) -> None:
    assert book.is_available()


def test_borrowed_book_is_not_available(book: Book) -> None:
    book.borrow()

    assert not book.is_available()


def test_returned_book_is_available_again(book: Book) -> None:
    book.borrow()

    book.return_book()

    assert book.is_available()
