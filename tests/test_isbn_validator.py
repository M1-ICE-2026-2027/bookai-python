import pytest

from bookai.isbn_validator import is_valid_isbn, is_valid_isbn10, is_valid_isbn13


@pytest.mark.parametrize(
    "isbn",
    [
        "9780321146533",  # Test-Driven Development, Kent Beck
        "9780201485677",  # Refactoring, Martin Fowler
    ],
)
def test_valid_isbn13(isbn: str) -> None:
    assert is_valid_isbn13(isbn)


def test_isbn13_with_separators() -> None:
    assert is_valid_isbn13("978-0-321-14653-3")


def test_isbn13_wrong_check_digit() -> None:
    assert not is_valid_isbn13("9780321146532")


@pytest.mark.parametrize(
    "isbn",
    [
        "978032114653",
        "97803211465333",
        "978032114653X",
        "978-0-321-1465a-3",
        "",
    ],
)
def test_invalid_isbn13(isbn: str) -> None:
    assert not is_valid_isbn13(isbn)


@pytest.mark.parametrize(
    "isbn",
    [
        "0321125215",  # Domain Driven Design, Eric Evans
        "020161622X",  # The Pragmatic Programmer, Hunt et Thomas
    ],
)
def test_valid_isbn10(isbn: str) -> None:
    assert is_valid_isbn10(isbn)


def test_isbn10_check_digit_x_counts_as_ten() -> None:
    assert is_valid_isbn10("020161622X")
    assert not is_valid_isbn10("0201616220")


def test_isbn10_lowercase_x() -> None:
    assert is_valid_isbn10("020161622x")


def test_isbn10_with_separators() -> None:
    assert is_valid_isbn10("0-201-61622-X")


def test_isbn10_wrong_check_digit() -> None:
    assert not is_valid_isbn10("0321125216")


@pytest.mark.parametrize(
    "isbn",
    [
        "032112521",
        "03211252155",
        "03211252X5",  # X ailleurs qu'en clé de contrôle
        "032112521a",
        "",
    ],
)
def test_invalid_isbn10(isbn: str) -> None:
    assert not is_valid_isbn10(isbn)


@pytest.mark.parametrize("isbn", ["9780321146533", "0321125215", "020161622X"])
def test_is_valid_isbn_accepts_both_lengths(isbn: str) -> None:
    assert is_valid_isbn(isbn)


@pytest.mark.parametrize("isbn", ["123", "97803211465", "", "9780321146532"])
def test_is_valid_isbn_rejects_the_rest(isbn: str) -> None:
    assert not is_valid_isbn(isbn)
