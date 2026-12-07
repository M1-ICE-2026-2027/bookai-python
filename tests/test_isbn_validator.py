import pytest

from bookai.isbn_validator import ISBNValidator


@pytest.mark.parametrize(
    "isbn",
    [
        "9780132350884",  # Clean Code
        "978-0-13-468599-1",  # Effective Java, 3e édition
        "978 0 201 63361 0",  # Design Patterns (GoF)
    ],
)
def test_valid_isbn13(isbn: str) -> None:
    assert ISBNValidator.is_valid(isbn)
    assert ISBNValidator.is_valid_isbn13(isbn)


@pytest.mark.parametrize(
    "isbn",
    [
        "0132350882",  # Clean Code
        "0-201-63361-2",  # Design Patterns (GoF)
        "0-8044-2957-X",  # clé de contrôle X
        "0-8044-2957-x",  # X en minuscule
    ],
)
def test_valid_isbn10(isbn: str) -> None:
    assert ISBNValidator.is_valid(isbn)
    assert ISBNValidator.is_valid_isbn10(isbn)


@pytest.mark.parametrize(
    "isbn",
    [
        "9780132350885",  # Clean Code, clé modifiée
        "0132350883",  # Clean Code ISBN-10, clé modifiée
        "0-8044-2958-X",  # X à la mauvaise place dans le calcul
        "X132350882",  # X ailleurs qu'en dernière position
        "978013235088X",  # pas de X en ISBN-13
        "013235088",  # trop court
        "97801323508840",  # trop long
        "abcdefghij",
        "",
    ],
)
def test_invalid_isbn(isbn: str) -> None:
    assert not ISBNValidator.is_valid(isbn)


def test_specific_validators_reject_wrong_length() -> None:
    assert not ISBNValidator.is_valid_isbn10("9780132350884")
    assert not ISBNValidator.is_valid_isbn13("0132350882")


def test_isbn10_rejects_invalid_check_character() -> None:
    assert not ISBNValidator.is_valid_isbn10("013235088Y")
