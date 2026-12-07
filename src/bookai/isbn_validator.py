"""Validation des ISBN-10 et ISBN-13 par leur clé de contrôle.

ISBN-10 : sum(chiffre_i * (10 - i)) pour i = 0..9 doit être divisible par 11.
          Le dernier caractère peut être « X », qui vaut 10.
ISBN-13 : sum(chiffre_i * poids_i), avec des poids alternés 1, 3, 1, 3...,
          doit être divisible par 10.
Les tirets et les espaces sont ignorés.
"""

ISBN_10_LENGTH = 10
ISBN_13_LENGTH = 13
ISBN_10_MODULUS = 11
ISBN_13_MODULUS = 10
ISBN_10_CHECK_X = "X"
ISBN_10_CHECK_X_VALUE = 10
ISBN_13_WEIGHTS = (1, 3)
IGNORED_SEPARATORS = ("-", " ")


class ISBNValidator:
    @staticmethod
    def is_valid(isbn: str) -> bool:
        normalized = ISBNValidator._normalize(isbn)
        if len(normalized) == ISBN_10_LENGTH:
            return ISBNValidator.is_valid_isbn10(normalized)
        if len(normalized) == ISBN_13_LENGTH:
            return ISBNValidator.is_valid_isbn13(normalized)
        return False

    @staticmethod
    def is_valid_isbn10(isbn: str) -> bool:
        normalized = ISBNValidator._normalize(isbn)
        if not ISBNValidator._has_isbn10_format(normalized):
            return False
        values = [*map(int, normalized[:-1]), ISBNValidator._isbn10_check_value(normalized[-1])]
        total = sum(value * (ISBN_10_LENGTH - i) for i, value in enumerate(values))
        return total % ISBN_10_MODULUS == 0

    @staticmethod
    def is_valid_isbn13(isbn: str) -> bool:
        normalized = ISBNValidator._normalize(isbn)
        if len(normalized) != ISBN_13_LENGTH or not normalized.isdigit():
            return False
        total = sum(
            int(digit) * ISBN_13_WEIGHTS[i % len(ISBN_13_WEIGHTS)]
            for i, digit in enumerate(normalized)
        )
        return total % ISBN_13_MODULUS == 0

    @staticmethod
    def _normalize(isbn: str) -> str:
        for separator in IGNORED_SEPARATORS:
            isbn = isbn.replace(separator, "")
        return isbn.upper()

    @staticmethod
    def _has_isbn10_format(isbn: str) -> bool:
        if len(isbn) != ISBN_10_LENGTH:
            return False
        body, check = isbn[:-1], isbn[-1]
        return body.isdigit() and (check.isdigit() or check == ISBN_10_CHECK_X)

    @staticmethod
    def _isbn10_check_value(check: str) -> int:
        return ISBN_10_CHECK_X_VALUE if check == ISBN_10_CHECK_X else int(check)
