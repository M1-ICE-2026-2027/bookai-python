"""Validation des ISBN-10 et ISBN-13 par leur clé de contrôle."""

ISBN10_LENGTH = 10
ISBN13_LENGTH = 13
ISBN10_MODULUS = 11
ISBN13_MODULUS = 10
ISBN10_CHECK_X = "X"
ISBN10_X_VALUE = 10
ISBN13_ODD_WEIGHT = 1
ISBN13_EVEN_WEIGHT = 3
SEPARATORS = ("-", " ")


class ISBNValidator:
    @staticmethod
    def is_valid(isbn: str) -> bool:
        cleaned = ISBNValidator._clean(isbn)
        if len(cleaned) == ISBN10_LENGTH:
            return ISBNValidator.is_valid_isbn10(cleaned)
        if len(cleaned) == ISBN13_LENGTH:
            return ISBNValidator.is_valid_isbn13(cleaned)
        return False

    @staticmethod
    def is_valid_isbn10(isbn: str) -> bool:
        """Somme des chiffres pondérés de 10 à 1, divisible par 11 ; la clé peut valoir X (10)."""
        cleaned = ISBNValidator._clean(isbn).upper()
        if len(cleaned) != ISBN10_LENGTH:
            return False
        body, check = cleaned[:-1], cleaned[-1]
        if not body.isdigit():
            return False
        if check == ISBN10_CHECK_X:
            check_value = ISBN10_X_VALUE
        elif check.isdigit():
            check_value = int(check)
        else:
            return False
        weighted_sum = sum(
            int(digit) * weight
            for digit, weight in zip(body, range(ISBN10_LENGTH, 1, -1), strict=True)
        )
        return (weighted_sum + check_value) % ISBN10_MODULUS == 0

    @staticmethod
    def is_valid_isbn13(isbn: str) -> bool:
        """Chiffres pondérés alternativement par 1 et 3 ; la somme doit être divisible par 10."""
        cleaned = ISBNValidator._clean(isbn)
        if len(cleaned) != ISBN13_LENGTH or not cleaned.isdigit():
            return False
        weighted_sum = sum(
            int(digit) * (ISBN13_ODD_WEIGHT if index % 2 == 0 else ISBN13_EVEN_WEIGHT)
            for index, digit in enumerate(cleaned)
        )
        return weighted_sum % ISBN13_MODULUS == 0

    @staticmethod
    def _clean(isbn: str) -> str:
        for separator in SEPARATORS:
            isbn = isbn.replace(separator, "")
        return isbn
