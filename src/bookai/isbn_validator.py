ISBN10_LENGTH = 10
ISBN10_MODULUS = 11
ISBN10_CHECK_X = "X"
ISBN10_CHECK_X_VALUE = 10

ISBN13_LENGTH = 13
ISBN13_MODULUS = 10
ISBN13_WEIGHTS = (1, 3)


class ISBNValidator:
    """Vérifie la clé de contrôle d'un ISBN-10 ou d'un ISBN-13.

    Les tirets et les espaces sont ignorés : "978-0-321-14653-3" est accepté.
    """

    @staticmethod
    def is_valid_isbn10(isbn: str) -> bool:
        digits = _normalize(isbn).upper()
        if len(digits) != ISBN10_LENGTH or not _has_valid_isbn10_format(digits):
            return False
        total = sum(
            _isbn10_char_value(char) * weight
            for char, weight in zip(digits, range(ISBN10_LENGTH, 0, -1), strict=True)
        )
        return total % ISBN10_MODULUS == 0

    @staticmethod
    def is_valid_isbn13(isbn: str) -> bool:
        digits = _normalize(isbn)
        if len(digits) != ISBN13_LENGTH or not digits.isdigit():
            return False
        total = sum(
            int(char) * ISBN13_WEIGHTS[position % 2] for position, char in enumerate(digits)
        )
        return total % ISBN13_MODULUS == 0

    @staticmethod
    def is_valid(isbn: str) -> bool:
        return ISBNValidator.is_valid_isbn10(isbn) or ISBNValidator.is_valid_isbn13(isbn)


def _normalize(isbn: str) -> str:
    return isbn.replace("-", "").replace(" ", "")


def _has_valid_isbn10_format(digits: str) -> bool:
    body, check = digits[:-1], digits[-1]
    return body.isdigit() and (check.isdigit() or check == ISBN10_CHECK_X)


def _isbn10_char_value(char: str) -> int:
    return ISBN10_CHECK_X_VALUE if char == ISBN10_CHECK_X else int(char)
