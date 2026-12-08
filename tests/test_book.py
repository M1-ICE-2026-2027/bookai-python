from bookai.book import Book


def test_book_exposes_its_attributes() -> None:
    book = Book("Dune", "Frank Herbert", 1965, "9780441172719")

    assert book.title() == "Dune"
    assert book.author() == "Frank Herbert"
    assert book.year() == 1965
    assert book.isbn() == "9780441172719"


def test_book_is_available_when_created() -> None:
    book = Book("Dune", "Frank Herbert", 1965, "9780441172719")

    assert book.is_available()


def test_borrowing_and_returning_book_updates_availability() -> None:
    book = Book("Dune", "Frank Herbert", 1965, "9780441172719")

    book.borrow()
    assert not book.is_available()

    book.return_book()
    assert book.is_available()
