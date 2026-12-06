import pytest

from bookai.book import Book


@pytest.fixture
def book() -> Book:
    return Book(
        title="Le Petit Prince",
        author="Antoine de Saint-Exupery",
        year=1943,
        isbn="978-2-07-040850-4",
    )


def test_title_returns_the_book_title(book: Book) -> None:
    # Arrange
    expected = "Le Petit Prince"

    # Act
    actual = book.title()

    # Assert
    assert actual == expected


def test_author_returns_the_book_author(book: Book) -> None:
    # Arrange
    expected = "Antoine de Saint-Exupery"

    # Act
    actual = book.author()

    # Assert
    assert actual == expected


def test_year_returns_the_publication_year(book: Book) -> None:
    # Arrange
    expected = 1943

    # Act
    actual = book.year()

    # Assert
    assert actual == expected


def test_isbn_returns_the_book_isbn(book: Book) -> None:
    # Arrange
    expected = "978-2-07-040850-4"

    # Act
    actual = book.isbn()

    # Assert
    assert actual == expected


def test_new_book_is_available(book: Book) -> None:
    # Arrange
    expected = True

    # Act
    actual = book.is_available()

    # Assert
    assert actual is expected


def test_borrow_makes_book_unavailable(book: Book) -> None:
    # Arrange
    assert book.is_available()

    # Act
    book.borrow()

    # Assert
    assert not book.is_available()


def test_borrow_is_idempotent_when_book_is_already_borrowed(book: Book) -> None:
    # Arrange
    book.borrow()

    # Act
    book.borrow()

    # Assert
    assert not book.is_available()


def test_return_book_makes_borrowed_book_available(book: Book) -> None:
    # Arrange
    book.borrow()
    assert not book.is_available()

    # Act
    book.return_book()

    # Assert
    assert book.is_available()


def test_return_book_is_idempotent_when_book_is_already_available(book: Book) -> None:
    # Arrange
    assert book.is_available()

    # Act
    book.return_book()

    # Assert
    assert book.is_available()


@pytest.mark.parametrize(
    ("title", "author", "year", "isbn"),
    [
        ("", "", 0, ""),
        ("A", "B", -1, "0"),
        ("Une aventure", "Alice Auteur", 2026, "978-0000000000"),
    ],
)
def test_constructor_preserves_all_attributes(
    title: str,
    author: str,
    year: int,
    isbn: str,
) -> None:
    # Arrange
    expected_title = title
    expected_author = author
    expected_year = year
    expected_isbn = isbn

    # Act
    book = Book(title=title, author=author, year=year, isbn=isbn)

    # Assert
    assert book.title() == expected_title
    assert book.author() == expected_author
    assert book.year() == expected_year
    assert book.isbn() == expected_isbn
    assert book.is_available()
