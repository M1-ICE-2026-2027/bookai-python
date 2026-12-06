import re

_ISBN10_LENGTH = 10
_ISBN13_LENGTH = 13
_ISBN10_MODULUS = 11
_ISBN13_MODULUS = 10
_ISBN10_X_VALUE = 10
_ISBN13_WEIGHTS = (1, 3)

_SEPARATORS = re.compile(r"[\s-]")
_ISBN10_FORMAT = re.compile(r"[0-9]{9}[0-9X]")
_ISBN13_FORMAT = re.compile(r"[0-9]{13}")


def _normalize(isbn: str) -> str:
    return _SEPARATORS.sub("", isbn).upper()


def is_valid_isbn10(isbn: str) -> bool:
    digits = _normalize(isbn)
    if not _ISBN10_FORMAT.fullmatch(digits):
        return False
    # une clé de contrôle qui vaut 10 s'écrit X
    total = sum(
        (_ISBN10_LENGTH - position) * (_ISBN10_X_VALUE if digit == "X" else int(digit))
        for position, digit in enumerate(digits)
    )
    return total % _ISBN10_MODULUS == 0


def is_valid_isbn13(isbn: str) -> bool:
    digits = _normalize(isbn)
    if not _ISBN13_FORMAT.fullmatch(digits):
        return False
    total = sum(int(digit) * _ISBN13_WEIGHTS[position % 2] for position, digit in enumerate(digits))
    return total % _ISBN13_MODULUS == 0


def is_valid_isbn(isbn: str) -> bool:
    digits = _normalize(isbn)
    if len(digits) == _ISBN10_LENGTH:
        return is_valid_isbn10(digits)
    if len(digits) == _ISBN13_LENGTH:
        return is_valid_isbn13(digits)
    return False
