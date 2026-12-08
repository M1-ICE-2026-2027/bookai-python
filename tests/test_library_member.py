import pytest
from bookai.book import Book
from bookai.library_member import LibraryMember

@pytest.fixture
def member() -> LibraryMember :
  return LibraryMember("M001", "Hani Winter", "hani.winter@dot.com")

@pytest.fixture
def book() -> Book :
  return Book("Dune", "Frank Herbert", 1965, "978-0441013593")

@pytest.fixture
def other_book() -> Book :
  return Book("1984", "George Orwell", 1949, "978-0451524935")

def test_constructor_with_invalid_email_raises() -> None :
  with pytest.raises(ValueError) :
    LibraryMember("M001", "Hani", "hani@example")

def test_constructor_sets_attributes(member: LibraryMember) -> None :
  assert member.member_id() == "M001"
  assert member.name() == "Hani Winter"
  assert member.email() == "hani.winter@dot.com"
  assert member.borrowed_books() == []

def test_borrow_book_adds_book_and_marks_it_unavailable(member: LibraryMember, book: Book) -> None :
  member.borrow_book(book)

  assert member.borrowed_books() == [book]
  assert not book.is_available()

def test_borrow_several_books(member: LibraryMember, book: Book, other_book: Book) -> None :
  member.borrow_book(book)
  member.borrow_book(other_book)

  assert member.borrowed_books() == [book, other_book]

def test_return_book_removes_book_and_marks_it_available(member: LibraryMember, book: Book) -> None :
  member.borrow_book(book)
  member.return_book(book)

  assert member.borrowed_books() == []
  assert book.is_available()

def test_calculator_without_books_returns_zero(member: LibraryMember) -> None :
  assert member.calculator() == 0

def test_calculator_with_book_divides_by_zero(member: LibraryMember, book: Book) -> None :
  member.borrow_book(book)
  with pytest.raises(ZeroDivisionError) :
    member.calculator()
