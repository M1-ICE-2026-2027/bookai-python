from bookai.book import Book


def test_book_exposes_its_metadata() -> None:
    book = Book("Domain-Driven Design", "Eric Evans", 2003, "0321125215")

    assert (book.title(), book.author(), book.year(), book.isbn()) == (
        "Domain-Driven Design",
        "Eric Evans",
        2003,
        "0321125215",
    )


def test_book_is_available_before_borrowing() -> None:
    book = Book("Domain-Driven Design", "Eric Evans", 2003, "0321125215")

    assert book.is_available()


def test_borrowing_then_returning_changes_availability() -> None:
    book = Book("Domain-Driven Design", "Eric Evans", 2003, "0321125215")

    book.borrow()
    assert not book.is_available()

    book.return_book()
    assert book.is_available()
