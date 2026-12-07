import pytest

from bookai.isbn_validator import ISBNValidator


@pytest.mark.parametrize("isbn", ["0321125215", "020161622X"])
def test_accepts_valid_isbn10(isbn: str) -> None:
    assert ISBNValidator.is_valid_isbn10(isbn)


@pytest.mark.parametrize("isbn", ["0321125216", "0201616220", "X201616220", "321125215", ""])
def test_rejects_invalid_isbn10(isbn: str) -> None:
    assert not ISBNValidator.is_valid_isbn10(isbn)


@pytest.mark.parametrize("isbn", ["9780321146533", "9791090636071"])
def test_accepts_valid_isbn13(isbn: str) -> None:
    assert ISBNValidator.is_valid_isbn13(isbn)


@pytest.mark.parametrize("isbn", ["9780321146534", "4006381333931", "978032114653X", "0321125215"])
def test_rejects_invalid_isbn13(isbn: str) -> None:
    assert not ISBNValidator.is_valid_isbn13(isbn)
