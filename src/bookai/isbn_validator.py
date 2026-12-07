import re


class ISBNValidator:
    @staticmethod
    def is_valid_isbn10(isbn: str) -> bool:
        """Check a compact ISBN-10, where the final X represents ten."""
        if not re.fullmatch(r"[0-9]{9}[0-9X]", isbn):
            return False
        check_digit = 10 if isbn[-1] == "X" else int(isbn[-1])
        weighted_sum = sum(int(digit) * (10 - i) for i, digit in enumerate(isbn[:-1]))
        return (weighted_sum + check_digit) % 11 == 0

    @staticmethod
    def is_valid_isbn13(isbn: str) -> bool:
        """Check the book prefix and alternating weights of a compact ISBN-13."""
        if not re.fullmatch(r"97[89][0-9]{10}", isbn):
            return False
        weighted_sum = sum(int(digit) * (1 if i % 2 == 0 else 3) for i, digit in enumerate(isbn))
        return weighted_sum % 10 == 0
