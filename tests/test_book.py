from bookai.book import Book


def test_new_book_exposes_its_details_and_is_available() -> None:
    book = Book("Domain-Driven Design", "Eric Evans", 2003, "0321125215")

    assert book.title() == "Domain-Driven Design"
    assert book.author() == "Eric Evans"
    assert book.year() == 2003
    assert book.isbn() == "0321125215"
    assert book.is_available()


def test_borrowing_and_returning_changes_availability() -> None:
    book = Book("Domain-Driven Design", "Eric Evans", 2003, "0321125215")

    book.borrow()
    assert not book.is_available()

    book.return_book()
    assert book.is_available()
