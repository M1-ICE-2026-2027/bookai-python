import pytest

from bookai.isbn_validator import ISBNValidator


@pytest.mark.parametrize(
    "isbn",
    [
        "0321125215",
        "020161622X",
        "0-8044-2957-x",
    ],
)
def test_isbn10_valid(isbn: str) -> None:
    is_valid = ISBNValidator.isbn10_est_valide(isbn)

    assert is_valid is True


@pytest.mark.parametrize(
    "isbn",
    [
        "9780321146533",
        "9791090636071",
        "978-0321146533",
    ],
)
def test_isbn13_valid(isbn: str) -> None:
    is_valid = ISBNValidator.isbn13_est_valide(isbn)

    assert is_valid is True


@pytest.mark.parametrize(
    "isbn",
    [
        "0321125216",
        "032112521",
        "03211252160",
        "032112521A",
        "X321125215",
        "abcdefghij",
        "",
    ],
)
def test_isbn10_invalid(isbn: str) -> None:
    is_valid = ISBNValidator.isbn10_est_valide(isbn)

    assert is_valid is False


@pytest.mark.parametrize(
    "isbn",
    [
        "9780321146534",
        "978032114653",
        "97803211465340",
        "978032114653X",
        "abcdefghijklm",
        "",
    ],
)
def test_isbn13_invalid(isbn: str) -> None:
    is_valid = ISBNValidator.isbn13_est_valide(isbn)

    assert is_valid is False


def test_isbn10_rejects_isbn13() -> None:
    assert ISBNValidator.isbn10_est_valide("9780321146533") is False


def test_isbn13_rejects_isbn10() -> None:
    assert ISBNValidator.isbn13_est_valide("0321125215") is False
