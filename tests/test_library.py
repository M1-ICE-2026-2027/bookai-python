from bookai.book import Book
from bookai.library import Library


def test_search_returns_all_copies_in_catalogue_order(book: Book) -> None:
    library = Library()
    other_copy = Book(book.title(), book.author(), book.year(), book.isbn())
    library.add_book(book)
    library.add_book(Book("Test-Driven Development", "Kent Beck", 2002, "9780321146533"))
    library.add_book(other_copy)

    assert library.search_book_by_title("domain-driven design") == [book, other_copy]


def test_search_matches_the_full_title_only(book: Book) -> None:
    library = Library()
    library.add_book(book)

    assert library.search_book_by_title(book.author()) == []
    assert library.search_book_by_title("Design") == []
