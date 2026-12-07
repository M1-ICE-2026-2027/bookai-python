import pytest

from bookai.book import Book


@pytest.fixture
def book() -> Book:
    return Book("Domain-Driven Design", "Eric Evans", 2003, "0321125215")
