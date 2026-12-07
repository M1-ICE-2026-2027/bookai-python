import pytest
from bookai.book import Book

@pytest.fixture
def book() -> Book :
  return Book("Dune", "Frank Herbert", 1965, "978-0441013593")

def test_constructor_sets_attributes(book: Book) -> None :
  assert book.title() == "Dune"
  assert book.author() == "Frank Herbert"
  assert book.year() == 1965
  assert book.isbn() == "978-0441013593"

def test_new_book_is_available(book: Book) -> None :
  assert book.is_available()

def test_borrow_makes_book_unavailable(book: Book) -> None :
  book.borrow()
  assert not book.is_available()

def test_return_makes_book_available_again(book: Book) -> None :
  book.borrow()
  book.return_book()
  assert book.is_available()