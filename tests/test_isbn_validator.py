import pytest

from bookai.isbn_validator import is_valid_isbn


@pytest.mark.parametrize("isbn", ["9780321146533", "020161622X", "0321125215"])
def test_accepts_valid_isbn(isbn: str) -> None:
    assert is_valid_isbn(isbn)


@pytest.mark.parametrize(
    "isbn",
    ["9780321146534", "0201616220", "0321125216", "020X616225", "123", "4006381333931"],
)
def test_rejects_invalid_isbn(isbn: str) -> None:
    assert not is_valid_isbn(isbn)
