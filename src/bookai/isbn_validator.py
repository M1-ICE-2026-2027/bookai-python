import re


def is_valid_isbn(isbn: str) -> bool:
    if re.fullmatch(r"[0-9]{9}[0-9X]", isbn):
        return _has_valid_isbn10_checksum(isbn)
    if re.fullmatch(r"97[89][0-9]{10}", isbn):
        return _has_valid_isbn13_checksum(isbn)
    return False


def _has_valid_isbn10_checksum(isbn: str) -> bool:
    last_character = isbn[-1]
    check_digit = 10 if last_character == "X" else int(last_character)
    weighted_sum = sum(
        int(digit) * weight for digit, weight in zip(isbn[:-1], range(10, 1, -1), strict=True)
    )
    return (weighted_sum + check_digit) % 11 == 0


def _has_valid_isbn13_checksum(isbn: str) -> bool:
    weighted_sum = sum(
        int(digit) * (1 if index % 2 == 0 else 3) for index, digit in enumerate(isbn)
    )
    return weighted_sum % 10 == 0
