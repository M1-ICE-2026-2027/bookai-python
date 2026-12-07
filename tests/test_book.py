from bookai.book import Book


def test_new_book_describes_its_edition(book: Book) -> None:
    assert (book.title(), book.author(), book.year(), book.isbn()) == (
        "Domain-Driven Design",
        "Eric Evans",
        2003,
        "0321125215",
    )
    assert book.is_available()


def test_borrow_and_return_change_availability(book: Book) -> None:
    book.borrow()
    assert not book.is_available()
    book.return_book()
    assert book.is_available()
