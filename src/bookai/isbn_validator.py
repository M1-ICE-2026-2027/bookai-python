class ISBNValidator:
    @staticmethod
    def is_valid_isbn10(isbn: str | None) -> bool:
        if not isinstance(isbn, str):
            return False

        value = isbn.replace("-", "")
        if len(value) != 10 or not value[:9].isascii() or not value[:9].isdigit():
            return False

        check_character = value[9].upper()
        if check_character == "X":
            check_digit = 10
        elif check_character.isascii() and check_character.isdigit():
            check_digit = int(check_character)
        else:
            return False

        checksum = sum(
            int(digit) * (10 - index)
            for index, digit in enumerate(value[:9])
        )
        return (checksum + check_digit) % 11 == 0

    @staticmethod
    def is_valid_isbn13(isbn: str | None) -> bool:
        if not isinstance(isbn, str):
            return False

        digits = isbn.replace("-", "")
        if (
            len(digits) != 13
            or not digits.isascii()
            or not digits.isdigit()
            or not digits.startswith(("978", "979"))
        ):
            return False

        checksum = sum(
            int(digit) * (1 if index % 2 == 0 else 3)
            for index, digit in enumerate(digits[:12])
        )
        expected_check_digit = (10 - checksum % 10) % 10
        return expected_check_digit == int(digits[12])
