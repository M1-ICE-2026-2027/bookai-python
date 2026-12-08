import re
from collections.abc import Sequence

class ISBNFormat :
  def __init__(self, pattern: str, weights: Sequence[int], modulus: int) -> None :
    self._pattern = re.compile(pattern)
    self._weights = weights
    self._modulus = modulus

  def is_valid(self, isbn: str) -> bool :
    normalized = ISBNFormat.normalize(isbn)
    return self._matches(normalized) and self._check_sum(normalized) % self._modulus == 0

  def _matches(self, isbn: str) -> bool :
    return self._pattern.fullmatch(isbn) is not None

  def _check_sum(self, isbn: str) -> int :
    return sum(ISBNFormat.value_of(char) * weight for char, weight in zip(isbn, self._weights))

  @staticmethod
  def normalize(isbn: str) -> str :
    return isbn.replace("-", "").replace(" ", "").upper()

  @staticmethod
  def value_of(char: str) -> int :
    return 10 if char == "X" else int(char)

class ISBNValidator :
  ISBN10 = ISBNFormat(r"\d{9}[\dX]", weights = range(10, 0, -1), modulus = 11)
  ISBN13 = ISBNFormat(r"97[89]\d{10}", weights = (1, 3) * 6 + (1,), modulus = 10)
  FORMATS = (ISBN10, ISBN13)

  @staticmethod
  def is_valid(isbn: str) -> bool :
    return any(isbn_format.is_valid(isbn) for isbn_format in ISBNValidator.FORMATS)
