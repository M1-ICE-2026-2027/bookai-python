import pytest

from bookai.isbn_validator import ISBNValidator


@pytest.fixture
def validator() -> ISBNValidator:
    return ISBNValidator()


def test_is_valid_isbn13_accepts_real_valid_isbn(validator: ISBNValidator) -> None:
    # Arrange
    isbn = "9780321146533"

    # Act
    result = validator.is_valid_isbn13(isbn)

    # Assert
    assert result is True


def test_is_valid_isbn13_rejects_modified_last_digit(validator: ISBNValidator) -> None:
    # Arrange
    isbn = "9780321146534"

    # Act
    result = validator.is_valid_isbn13(isbn)

    # Assert
    assert result is False


def test_is_valid_isbn10_accepts_real_valid_isbn_with_x(validator: ISBNValidator) -> None:
    # Arrange
    isbn = "020161622X"

    # Act
    result = validator.is_valid_isbn10(isbn)

    # Assert
    assert result is True


def test_is_valid_isbn10_accepts_real_valid_isbn(validator: ISBNValidator) -> None:
    # Arrange
    isbn = "0321125215"

    # Act
    result = validator.is_valid_isbn10(isbn)

    # Assert
    assert result is True


def test_is_valid_isbn10_rejects_modified_x_isbn(validator: ISBNValidator) -> None:
    # Arrange
    isbn = "0201616220"

    # Act
    result = validator.is_valid_isbn10(isbn)

    # Assert
    assert result is False


def test_is_valid_isbn10_rejects_modified_last_digit(validator: ISBNValidator) -> None:
    # Arrange
    isbn = "0321125216"

    # Act
    result = validator.is_valid_isbn10(isbn)

    # Assert
    assert result is False


def test_is_valid_isbn10_rejects_too_short_isbn(validator: ISBNValidator) -> None:
    # Arrange
    isbn = "032112521"

    # Act
    result = validator.is_valid_isbn10(isbn)

    # Assert
    assert result is False


def test_is_valid_isbn10_rejects_too_long_isbn(validator: ISBNValidator) -> None:
    # Arrange
    isbn = "03211252150"

    # Act
    result = validator.is_valid_isbn10(isbn)

    # Assert
    assert result is False


def test_is_valid_isbn10_rejects_non_numeric_characters(validator: ISBNValidator) -> None:
    # Arrange
    isbn = "0321125A15"

    # Act
    result = validator.is_valid_isbn10(isbn)

    # Assert
    assert result is False


def test_is_valid_isbn10_rejects_empty_string(validator: ISBNValidator) -> None:
    # Arrange
    isbn = ""

    # Act
    result = validator.is_valid_isbn10(isbn)

    # Assert
    assert result is False


def test_is_valid_isbn13_rejects_too_short_isbn(validator: ISBNValidator) -> None:
    # Arrange
    isbn = "978032114653"

    # Act
    result = validator.is_valid_isbn13(isbn)

    # Assert
    assert result is False


def test_is_valid_isbn13_rejects_too_long_isbn(validator: ISBNValidator) -> None:
    # Arrange
    isbn = "97803211465333"

    # Act
    result = validator.is_valid_isbn13(isbn)

    # Assert
    assert result is False


def test_is_valid_isbn13_rejects_non_numeric_characters(validator: ISBNValidator) -> None:
    # Arrange
    isbn = "97803211465A3"

    # Act
    result = validator.is_valid_isbn13(isbn)

    # Assert
    assert result is False


def test_is_valid_isbn13_rejects_empty_string(validator: ISBNValidator) -> None:
    # Arrange
    isbn = ""

    # Act
    result = validator.is_valid_isbn13(isbn)

    # Assert
    assert result is False


def test_is_valid_isbn_accepts_real_valid_isbn10(validator: ISBNValidator) -> None:
    # Arrange
    isbn = "0321125215"

    # Act
    result = validator.is_valid_isbn(isbn)

    # Assert
    assert result is True


def test_is_valid_isbn_accepts_real_valid_isbn10_with_x(
    validator: ISBNValidator,
) -> None:
    # Arrange
    isbn = "020161622X"

    # Act
    result = validator.is_valid_isbn(isbn)

    # Assert
    assert result is True


def test_is_valid_isbn_accepts_real_valid_isbn13(validator: ISBNValidator) -> None:
    # Arrange
    isbn = "9780321146533"

    # Act
    result = validator.is_valid_isbn(isbn)

    # Assert
    assert result is True


def test_is_valid_isbn_rejects_empty_string(validator: ISBNValidator) -> None:
    # Arrange
    isbn = ""

    # Act
    result = validator.is_valid_isbn(isbn)

    # Assert
    assert result is False
