import pytest
from bookai.isbn_validator import ISBNValidator

# données de référence (livres existants)
ISBN10_DDD_EVANS = "0321125215"
ISBN10_PRAGMATIC_PROGRAMMER = "020161622X"
ISBN13_TDD_KENT_BECK = "9780321146533"

# ---- ISBN10 -----

def test_isbn10_valid_is_accepted() -> None :
  isbn = ISBN10_DDD_EVANS
  result = ISBNValidator.ISBN10.is_valid(isbn)
  
  assert result is True

def test_isbn10_valid_with_x_check_digit_is_accepted() -> None :
  isbn = ISBN10_PRAGMATIC_PROGRAMMER
  result = ISBNValidator.ISBN10.is_valid(isbn)
  
  assert result is True

def test_isbn10_with_lowercase_x_is_accepted() -> None :
  isbn = "020161622x"
  result = ISBNValidator.ISBN10.is_valid(isbn)
  
  assert result is True

def test_isbn10_with_wrong_check_digit_is_rejected() -> None :
  isbn = "0321125216"
  result = ISBNValidator.ISBN10.is_valid(isbn)
  
  assert result is False

def test_isbn10_with_wrong_digit_instead_of_x_is_rejected() -> None :
  isbn = "0201616229"
  result = ISBNValidator.ISBN10.is_valid(isbn)
  
  assert result is False

@pytest.mark.parametrize("isbn", [
  "032112521",     # trop court
  "03211252155",   # trop long
  "X321125215",    # X ailleurs qu'en dernière position
  "03211A5215",    # lettre au milieu
  "",
])
def test_isbn10_malformed_is_rejected(isbn: str) -> None :
  result = ISBNValidator.ISBN10.is_valid(isbn)
  
  assert result is False

# ---- ISBN13 -----

def test_isbn13_valid_is_accepted() -> None :
  isbn = ISBN13_TDD_KENT_BECK
  result = ISBNValidator.ISBN13.is_valid(isbn)

  assert result is True

def test_isbn13_with_wrong_check_digit_is_rejected() -> None :
  isbn = "9780321146534"
  result = ISBNValidator.ISBN13.is_valid(isbn)

  assert result is False

def test_isbn13_with_hyphens_is_accepted() -> None :
  isbn = "978-0-321-14653-3"
  result = ISBNValidator.ISBN13.is_valid(isbn)

  assert result is True

def test_isbn13_without_978_or_979_prefix_is_rejected() -> None :
  isbn = "1230321146533"
  result = ISBNValidator.ISBN13.is_valid(isbn)

  assert result is False

@pytest.mark.parametrize("isbn", [
  "978032114653",     # trop court
  "97803211465330",   # trop long
  "978032114653X",    # X interdit en ISBN-13
  "978O321146533",    # lettre O au lieu de 0
  "",
])
def test_isbn13_malformed_is_rejected(isbn: str) -> None :
  result = ISBNValidator.ISBN13.is_valid(isbn)
  
  assert result is False

# ---- is_valid -----

def test_is_valid_accepts_isbn10() -> None :
  result = ISBNValidator.is_valid(ISBN10_DDD_EVANS)
  
  assert result is True

def test_is_valid_accepts_isbn13() -> None :
  result = ISBNValidator.is_valid(ISBN13_TDD_KENT_BECK)
  
  assert result is True

def test_is_valid_rejects_invalid_isbn() -> None :
  result = ISBNValidator.is_valid("0321125216")
  
  assert result is False