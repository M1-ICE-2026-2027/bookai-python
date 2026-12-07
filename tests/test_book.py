from src.bookai.book import Book


def test_book_metadata_and_initial_availability() -> None:
    book = Book("The Great Gatsby", "F. Scott Fitzgerald", 1925, "978-0-7432-7356-5")

    assert book.title() == "The Great Gatsby"
    assert book.author() == "F. Scott Fitzgerald"
    assert book.year() == 1925
    assert book.isbn() == "978-0-7432-7356-5"
    assert book.is_available()


def test_borrow_makes_book_unavailable() -> None:
    book = Book("The Great Gatsby", "F. Scott Fitzgerald", 1925, "978-0-7432-7356-5")

    book.borrow()

    assert not book.is_available()


def test_return_book_makes_it_available_again() -> None:
    book = Book("The Great Gatsby", "F. Scott Fitzgerald", 1925, "978-0-7432-7356-5")
    book.borrow()

    book.return_book()

    assert book.is_available()
