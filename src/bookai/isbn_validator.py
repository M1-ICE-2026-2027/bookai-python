import re

_ISBN10 = re.compile(r"[0-9]{9}[0-9X]")
_ISBN13 = re.compile(r"97[89][0-9]{10}")
_ISBN13_WEIGHTS = (1, 3) * 6 + (1,)


class ISBNValidator:
    """Check the format and checksum of ISBNs, ignoring spaces and hyphens."""

    @staticmethod
    def _normalize(isbn: str) -> str:
        return isbn.replace("-", "").replace(" ", "").upper()

    @staticmethod
    def is_valid_isbn10(isbn: str) -> bool:
        value = ISBNValidator._normalize(isbn)
        if _ISBN10.fullmatch(value) is None:
            return False

        check_digit = 10 if value[-1] == "X" else int(value[-1])
        weighted_sum = sum(int(digit) * (10 - index) for index, digit in enumerate(value[:-1]))
        return (weighted_sum + check_digit) % 11 == 0

    @staticmethod
    def is_valid_isbn13(isbn: str) -> bool:
        value = ISBNValidator._normalize(isbn)
        if _ISBN13.fullmatch(value) is None:
            return False

        weighted_sum = sum(
            int(digit) * weight for digit, weight in zip(value, _ISBN13_WEIGHTS, strict=True)
        )
        return weighted_sum % 10 == 0
