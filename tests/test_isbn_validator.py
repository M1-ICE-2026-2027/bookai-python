import pytest

from bookai.isbn_validator import ISBNValidator


@pytest.mark.parametrize(
    "isbn",
    [
        "0-306-40615-2",
        "080442957x",
        "020161622X",  # The Pragmatic Programmer (1999), ISBN-10 with X.
        "0321125215",  # Domain-Driven Design by Eric Evans.
    ],
)
def test_valid_isbn10(isbn: str) -> None:
    assert ISBNValidator.is_valid_isbn10(isbn)


@pytest.mark.parametrize(
    "isbn",
    ["0-306-40615-3", "123456789", "12345678A0", "020161622A", None],
)
def test_invalid_isbn10(isbn: str | None) -> None:
    assert not ISBNValidator.is_valid_isbn10(isbn)


@pytest.mark.parametrize(
    "isbn",
    [
        "978-0-7432-7356-5",
        "9780743273565",
        "9780321146533",  # Test-Driven Development by Kent Beck.
    ],
)
def test_valid_isbn13(isbn: str) -> None:
    assert ISBNValidator.is_valid_isbn13(isbn)


@pytest.mark.parametrize(
    "isbn",
    [
        "978-0-7432-7356-4",
        "9770743273565",
        "978074327356X",
        "978-0-321-14653",  # Malformed: only 12 digits after removing hyphens.
        None,
    ],
)
def test_invalid_isbn13(isbn: str | None) -> None:
    assert not ISBNValidator.is_valid_isbn13(isbn)
