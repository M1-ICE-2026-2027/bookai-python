import pytest

from bookai.isbn_validator import ISBNValidator


@pytest.mark.parametrize("isbn", ["0321125215", "020161622X", "0-201-61622-x", "0 321 12521 5"])
def test_accepts_valid_isbn10(isbn: str) -> None:
    assert ISBNValidator.is_valid_isbn10(isbn)


@pytest.mark.parametrize("isbn", ["0321125216", "0201616229", "X201616225", "", "9780321146533"])
def test_rejects_invalid_isbn10(isbn: str) -> None:
    assert not ISBNValidator.is_valid_isbn10(isbn)


@pytest.mark.parametrize("isbn", ["9780321146533", "978-0-321-14653-3", "9791234567896"])
def test_accepts_valid_isbn13(isbn: str) -> None:
    assert ISBNValidator.is_valid_isbn13(isbn)


@pytest.mark.parametrize(
    "isbn", ["9780321146534", "978032114653X", "9770321146534", "978032114653", "0321125215"]
)
def test_rejects_invalid_isbn13(isbn: str) -> None:
    assert not ISBNValidator.is_valid_isbn13(isbn)
