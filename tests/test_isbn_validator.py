import pytest

from bookai.isbn_validator import ISBNValidator

# Vrais ISBN donnés par le tutoriel
TDD_KENT_BECK_ISBN13 = "9780321146533"
PRAGMATIC_PROGRAMMER_ISBN10_WITH_X = "020161622X"
DDD_ERIC_EVANS_ISBN10 = "0321125215"


def test_valid_isbn13_is_accepted() -> None:
    isbn = TDD_KENT_BECK_ISBN13

    result = ISBNValidator.is_valid(isbn)

    assert result


def test_valid_isbn10_is_accepted() -> None:
    isbn = DDD_ERIC_EVANS_ISBN10

    result = ISBNValidator.is_valid(isbn)

    assert result


def test_valid_isbn10_ending_with_x_is_accepted() -> None:
    isbn = PRAGMATIC_PROGRAMMER_ISBN10_WITH_X

    result = ISBNValidator.is_valid(isbn)

    assert result


def test_isbn10_ending_with_lowercase_x_is_accepted() -> None:
    isbn = PRAGMATIC_PROGRAMMER_ISBN10_WITH_X.lower()

    result = ISBNValidator.is_valid(isbn)

    assert result


def test_isbn13_with_hyphens_is_accepted() -> None:
    isbn = "978-0-321-14653-3"

    result = ISBNValidator.is_valid(isbn)

    assert result


@pytest.mark.parametrize(
    "isbn",
    [
        "9780321146534",  # ISBN-13 : clé de contrôle modifiée
        "0321125216",  # ISBN-10 : clé de contrôle modifiée
        "0201616221",  # ISBN-10 : X remplacé par 1
    ],
)
def test_isbn_with_wrong_check_digit_is_rejected(isbn: str) -> None:
    result = ISBNValidator.is_valid(isbn)

    assert not result


@pytest.mark.parametrize(
    "isbn",
    [
        "",
        "12345",
        "97803211465331",  # 14 chiffres
        "97803211465AB",  # lettres dans un ISBN-13
        "X201616220",  # X ailleurs qu'en dernière position
        "978032114653X",  # X interdit en ISBN-13
    ],
)
def test_isbn_with_wrong_format_is_rejected(isbn: str) -> None:
    result = ISBNValidator.is_valid(isbn)

    assert not result


def test_isbn13_is_not_accepted_as_isbn10() -> None:
    result = ISBNValidator.is_valid_isbn10(TDD_KENT_BECK_ISBN13)

    assert not result


def test_isbn10_is_not_accepted_as_isbn13() -> None:
    result = ISBNValidator.is_valid_isbn13(DDD_ERIC_EVANS_ISBN10)

    assert not result
