from bookai.isbn_validator import ISBNValidator

# ISBN réels donnés par le tutoriel
TDD_KENT_BECK_ISBN13 = "9780321146533"
PRAGMATIC_PROGRAMMER_ISBN10_WITH_X = "020161622X"
DDD_EVANS_ISBN10 = "0321125215"


# --- ISBN-13 ---------------------------------------------------------------


def test_isbn13_valid() -> None:
    # Arrange
    isbn = TDD_KENT_BECK_ISBN13
    # Act
    result = ISBNValidator.is_valid_isbn13(isbn)
    # Assert
    assert result


def test_isbn13_valid_with_hyphens() -> None:
    isbn = "978-0-321-14653-3"

    result = ISBNValidator.is_valid_isbn13(isbn)

    assert result


def test_isbn13_wrong_check_digit_is_invalid() -> None:
    isbn = "9780321146534"  # dernier chiffre modifié

    result = ISBNValidator.is_valid_isbn13(isbn)

    assert not result


def test_isbn13_too_short_is_invalid() -> None:
    isbn = "978032114653"

    result = ISBNValidator.is_valid_isbn13(isbn)

    assert not result


def test_isbn13_with_letter_is_invalid() -> None:
    isbn = "978032114653A"

    result = ISBNValidator.is_valid_isbn13(isbn)

    assert not result


# --- ISBN-10 ---------------------------------------------------------------


def test_isbn10_valid() -> None:
    isbn = DDD_EVANS_ISBN10

    result = ISBNValidator.is_valid_isbn10(isbn)

    assert result


def test_isbn10_valid_with_x_check_digit() -> None:
    isbn = PRAGMATIC_PROGRAMMER_ISBN10_WITH_X

    result = ISBNValidator.is_valid_isbn10(isbn)

    assert result


def test_isbn10_valid_with_lowercase_x() -> None:
    isbn = "020161622x"

    result = ISBNValidator.is_valid_isbn10(isbn)

    assert result


def test_isbn10_wrong_check_digit_is_invalid() -> None:
    isbn = "0321125216"  # dernier chiffre modifié

    result = ISBNValidator.is_valid_isbn10(isbn)

    assert not result


def test_isbn10_x_not_in_last_position_is_invalid() -> None:
    isbn = "02016162X2"

    result = ISBNValidator.is_valid_isbn10(isbn)

    assert not result


def test_isbn10_too_long_is_invalid() -> None:
    isbn = "03211252155"

    result = ISBNValidator.is_valid_isbn10(isbn)

    assert not result


# --- is_valid (l'un ou l'autre) -------------------------------------------


def test_is_valid_accepts_isbn10() -> None:
    assert ISBNValidator.is_valid(DDD_EVANS_ISBN10)


def test_is_valid_accepts_isbn13() -> None:
    assert ISBNValidator.is_valid(TDD_KENT_BECK_ISBN13)


def test_is_valid_rejects_garbage() -> None:
    assert not ISBNValidator.is_valid("pas un isbn")
