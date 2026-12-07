from bookai.book import Book


def make_book() -> Book:
    return Book("Clean Code", "Robert C. Martin", 2008, "9780132350884")


def test_constructor_sets_all_fields() -> None:
    book = make_book()

    assert book.title() == "Clean Code"
    assert book.author() == "Robert C. Martin"
    assert book.year() == 2008
    assert book.isbn() == "9780132350884"


def test_new_book_is_available() -> None:
    assert make_book().is_available()


def test_borrow_then_return_changes_availability() -> None:
    book = make_book()

    book.borrow()
    assert not book.is_available()

    book.return_book()
    assert book.is_available()
