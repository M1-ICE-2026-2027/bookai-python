from bookai.book import Book


def test_book_initial_values() -> None:
    book = Book("1984", "George Orwell", 1949, "9780451524935")

    assert book.title() == "1984"
    assert book.author() == "George Orwell"
    assert book.year() == 1949
    assert book.isbn() == "9780451524935"
    assert book.is_available() is True


def test_book_can_be_borrowed() -> None:
    book = Book("Le Petit Prince", "Antoine de Saint-Exupéry", 1943, "9782070612758")

    book.borrow()

    assert book.is_available() is False


def test_book_can_be_returned() -> None:
    book = Book("Dune", "Frank Herbert", 1965, "9782266320485")
    book.borrow()

    book.return_book()

    assert book.is_available() is True
