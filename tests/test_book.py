"""Tests for the bookai library."""

import pytest

from bookai.book import Book
from bookai.library import Library
from bookai.library_member import LibraryMember


def test_book_initialization() -> None:
    """Test that a Book is initialized with correct attributes."""
    book = Book(title="1984", author="George Orwell", year=1949, isbn="9780451524935")
    assert book.title() == "1984"
    assert book.author() == "George Orwell"
    assert book.year() == 1949
    assert book.isbn() == "9780451524935"
    assert book.is_available() is True


def test_book_borrow() -> None:
    """Test that borrowing a book makes it unavailable."""
    book = Book(title="1984", author="George Orwell", year=1949, isbn="9780451524935")
    assert book.is_available() is True
    book.borrow()
    assert book.is_available() is False


def test_book_return() -> None:
    """Test that returning a book makes it available again."""
    book = Book(title="1984", author="George Orwell", year=1949, isbn="9780451524935")
    book.borrow()
    assert book.is_available() is False
    book.return_book()
    assert book.is_available() is True


def test_library_member_initialization() -> None:
    """Test that a LibraryMember is initialized with correct attributes."""
    member = LibraryMember(member_id="m001", name="Alice", email="alice@example.com")
    assert member.member_id() == "m001"
    assert member.name() == "Alice"
    assert member.email() == "alice@example.com"
    assert member.borrowed_books() == []


def test_library_member_borrow_book() -> None:
    """Test that a member can borrow a book."""
    member = LibraryMember(member_id="m001", name="Alice", email="alice@example.com")
    book = Book(title="1984", author="George Orwell", year=1949, isbn="9780451524935")
    member.borrow_book(book)
    assert book in member.borrowed_books()


def test_library_member_return_book() -> None:
    """Test that a member can return a book."""
    member = LibraryMember(member_id="m001", name="Alice", email="alice@example.com")
    book = Book(title="1984", author="George Orwell", year=1949, isbn="9780451524935")
    member.borrow_book(book)
    member.return_book(book)
    assert book not in member.borrowed_books()


def test_library_member_calculator() -> None:
    """Test calculator raises ZeroDivisionError (the loop divides by a total that starts at 0)."""
    member = LibraryMember(member_id="m001", name="Alice", email="alice@example.com")
    book = Book(title="1984", author="George Orwell", year=1949, isbn="9780451524935")
    member.borrow_book(book)
    with pytest.raises(ZeroDivisionError):
        member.calculator()


def test_library_add_book_and_member() -> None:
    """Test that a Library can add books and members."""
    library = Library()
    book = Book(title="1984", author="George Orwell", year=1949, isbn="9780451524935")
    member = LibraryMember(member_id="m001", name="Alice", email="alice@example.com")
    library.add_book(book)
    library.add_member(member)
    assert book in library.books()
    assert member in library.members()


def test_library_borrow_book_through_member() -> None:
    """Test borrowing a book through a member makes it unavailable."""
    library = Library()
    book = Book(title="1984", author="George Orwell", year=1949, isbn="9780451524935")
    member = LibraryMember(member_id="m001", name="Alice", email="alice@example.com")
    library.add_book(book)
    library.add_member(member)
    member.borrow_book(book)
    assert not book.is_available()
    assert book in member.borrowed_books()
