class ISBNValidator:
    _ISBN10_LENGTH = 10
    _ISBN10_MODULUS = 11
    _ISBN10_X_VALUE = 10

    _ISBN13_LENGTH = 13
    _ISBN13_MODULUS = 10
    _ISBN13_PREFIXES = ("978", "979")
    _ISBN13_WEIGHTS = (1, 3)

    @staticmethod
    def _normalize(isbn: str | None) -> str | None:
        if not isinstance(isbn, str):
            return None
        return isbn.replace("-", "")

    @classmethod
    def is_valid_isbn10(cls, isbn: str | None) -> bool:
        value = cls._normalize(isbn)
        if value is None or len(value) != cls._ISBN10_LENGTH:
            return False

        body = value[:-1]
        if not body.isascii() or not body.isdigit():
            return False

        check_character = value[-1].upper()
        if check_character == "X":
            check_digit = cls._ISBN10_X_VALUE
        elif check_character.isascii() and check_character.isdigit():
            check_digit = int(check_character)
        else:
            return False

        checksum = sum(
            int(digit) * (cls._ISBN10_LENGTH - index) for index, digit in enumerate(body)
        )
        return (checksum + check_digit) % cls._ISBN10_MODULUS == 0

    @classmethod
    def is_valid_isbn13(cls, isbn: str | None) -> bool:
        digits = cls._normalize(isbn)
        if (
            digits is None
            or len(digits) != cls._ISBN13_LENGTH
            or not digits.isascii()
            or not digits.isdigit()
            or not digits.startswith(cls._ISBN13_PREFIXES)
        ):
            return False

        body = digits[:-1]
        checksum = sum(
            int(digit) * cls._ISBN13_WEIGHTS[index % len(cls._ISBN13_WEIGHTS)]
            for index, digit in enumerate(body)
        )
        expected_check_digit = (
            cls._ISBN13_MODULUS - checksum % cls._ISBN13_MODULUS
        ) % cls._ISBN13_MODULUS
        return expected_check_digit == int(digits[-1])
