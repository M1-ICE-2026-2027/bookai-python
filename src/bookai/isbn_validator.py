from typing import Final

ISBN10_LENGTH: Final[int] = 10
ISBN13_LENGTH: Final[int] = 13
ISBN10_MODULUS: Final[int] = 11
ISBN13_MODULUS: Final[int] = 10
ISBN10_X_VALUE: Final[int] = 10
ISBN13_ODD_WEIGHT: Final[int] = 1
ISBN13_EVEN_WEIGHT: Final[int] = 3
ISBN10_CHECK_WEIGHT: Final[int] = 10
X_CHECK_CHARACTER: Final[str] = "X"


class ISBNValidator:
    @staticmethod
    def _normalize(isbn: str) -> str:
        return isbn.replace("-", "").replace(" ", "").upper()

    @staticmethod
    def _has_valid_isbn10_format(normalized: str) -> bool:
        if len(normalized) != ISBN10_LENGTH:
            return False
        if not normalized[:-1].isdigit():
            return False

        check_character = normalized[-1]
        return check_character.isdigit() or check_character == X_CHECK_CHARACTER

    @staticmethod
    def _has_valid_isbn13_format(normalized: str) -> bool:
        return len(normalized) == ISBN13_LENGTH and normalized.isdigit()

    @staticmethod
    def _isbn10_check_digit(normalized: str) -> int:
        check_character = normalized[-1]
        if check_character == X_CHECK_CHARACTER:
            return ISBN10_X_VALUE
        return int(check_character)

    @staticmethod
    def is_valid_isbn(isbn: str) -> bool:
        normalized = ISBNValidator._normalize(isbn)
        if len(normalized) == ISBN10_LENGTH:
            return ISBNValidator.is_valid_isbn10(normalized)
        if len(normalized) == ISBN13_LENGTH:
            return ISBNValidator.is_valid_isbn13(normalized)
        return False

    @staticmethod
    def is_valid_isbn10(isbn: str) -> bool:
        normalized = ISBNValidator._normalize(isbn)
        if not ISBNValidator._has_valid_isbn10_format(normalized):
            return False

        total = sum(
            position * int(digit)
            for position, digit in enumerate(
                normalized[:-1],
                start=1,
            )
        )
        check_digit = ISBNValidator._isbn10_check_digit(normalized)
        total += ISBN10_CHECK_WEIGHT * check_digit
        return total % ISBN10_MODULUS == 0

    @staticmethod
    def is_valid_isbn13(isbn: str) -> bool:
        normalized = ISBNValidator._normalize(isbn)
        if not ISBNValidator._has_valid_isbn13_format(normalized):
            return False

        total = sum(
            int(digit) * (ISBN13_ODD_WEIGHT if position % 2 == 0 else ISBN13_EVEN_WEIGHT)
            for position, digit in enumerate(normalized)
        )
        return total % ISBN13_MODULUS == 0
