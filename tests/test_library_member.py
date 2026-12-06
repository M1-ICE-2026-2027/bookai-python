import pytest

from bookai.book import Book
from bookai.library_member import LibraryMember


@pytest.fixture
def member() -> LibraryMember:
    return LibraryMember(
        member_id="MEM-001",
        name="Alice Dupont",
        email="alice.dupont@example.com",
    )


@pytest.fixture
def book() -> Book:
    return Book(
        title="Le Petit Prince",
        author="Antoine de Saint-Exupery",
        year=1943,
        isbn="978-2-07-040850-4",
    )


def test_member_id_returns_the_identifier(member: LibraryMember) -> None:
    # Arrange
    expected = "MEM-001"

    # Act
    actual = member.member_id()

    # Assert
    assert actual == expected


def test_name_returns_the_member_name(member: LibraryMember) -> None:
    # Arrange
    expected = "Alice Dupont"

    # Act
    actual = member.name()

    # Assert
    assert actual == expected


def test_email_returns_the_member_email(member: LibraryMember) -> None:
    # Arrange
    expected = "alice.dupont@example.com"

    # Act
    actual = member.email()

    # Assert
    assert actual == expected


def test_new_member_has_no_borrowed_books(member: LibraryMember) -> None:
    # Arrange
    expected: list[Book] = []

    # Act
    actual = member.borrowed_books()

    # Assert
    assert actual == expected


@pytest.mark.parametrize(
    ("member_id", "name", "email"),
    [
        ("", "", ""),
        ("MEM-002", "Bob Martin", "bob@example.com"),
        ("MEM-003", "Jean Dupont", "jean.dupont@example.com"),
    ],
)
def test_constructor_preserves_all_attributes(
    member_id: str,
    name: str,
    email: str,
) -> None:
    # Arrange
    expected_member_id = member_id
    expected_name = name
    expected_email = email

    # Act
    member = LibraryMember(member_id=member_id, name=name, email=email)

    # Assert
    assert member.member_id() == expected_member_id
    assert member.name() == expected_name
    assert member.email() == expected_email
    assert member.borrowed_books() == []


def test_borrow_book_adds_it_to_member_and_makes_it_unavailable(
    member: LibraryMember,
    book: Book,
) -> None:
    # Arrange
    assert book.is_available()
    assert member.borrowed_books() == []

    # Act
    member.borrow_book(book)

    # Assert
    assert member.borrowed_books() == [book]
    assert not book.is_available()


def test_borrow_book_can_add_multiple_books(
    member: LibraryMember,
) -> None:
    # Arrange
    first_book = Book("Premier", "Auteur 1", 2001, "ISBN-1")
    second_book = Book("Second", "Auteur 2", 2002, "ISBN-2")

    # Act
    member.borrow_book(first_book)
    member.borrow_book(second_book)

    # Assert
    assert member.borrowed_books() == [first_book, second_book]
    assert not first_book.is_available()
    assert not second_book.is_available()


def test_borrow_book_twice_adds_the_same_book_twice(
    member: LibraryMember,
    book: Book,
) -> None:
    # Arrange
    assert member.borrowed_books() == []

    # Act
    member.borrow_book(book)
    member.borrow_book(book)

    # Assert
    assert member.borrowed_books() == [book, book]
    assert not book.is_available()


def test_return_book_removes_it_from_member_and_makes_it_available(
    member: LibraryMember,
    book: Book,
) -> None:
    # Arrange
    member.borrow_book(book)
    assert member.borrowed_books() == [book]
    assert not book.is_available()

    # Act
    member.return_book(book)

    # Assert
    assert member.borrowed_books() == []
    assert book.is_available()


def test_returning_unborrowed_book_raises_value_error(
    member: LibraryMember,
    book: Book,
) -> None:
    # Arrange
    assert member.borrowed_books() == []

    # Act
    with pytest.raises(ValueError, match="not in list"):
        member.return_book(book)

    # Assert
    assert member.borrowed_books() == []
    assert book.is_available()


def test_calculator_returns_zero_when_no_book_is_borrowed(
    member: LibraryMember,
) -> None:
    # Arrange
    assert member.borrowed_books() == []

    # Act
    result = member.calculator()

    # Assert
    assert result == 0


def test_calculator_raises_zero_division_error_for_a_borrowed_book(
    member: LibraryMember,
    book: Book,
) -> None:
    # Arrange
    member.borrow_book(book)

    # Act / Assert
    with pytest.raises(ZeroDivisionError):
        member.calculator()


def test_is_valid_email_accepts_valid_email() -> None:
    # Arrange
    member = LibraryMember("MEM-004", "Alice Martin", "alice.martin@example.com")

    # Act
    result = member.is_valid_email()

    # Assert
    assert result is True


def test_is_valid_email_accepts_subdomain() -> None:
    # Arrange
    member = LibraryMember("MEM-005", "Bob Martin", "bob@mail.example.fr")

    # Act
    result = member.is_valid_email()

    # Assert
    assert result is True


def test_is_valid_email_rejects_empty_string() -> None:
    # Arrange
    member = LibraryMember("MEM-006", "Alice Martin", "")

    # Act
    result = member.is_valid_email()

    # Assert
    assert result is False


def test_is_valid_email_rejects_missing_at_sign() -> None:
    # Arrange
    member = LibraryMember("MEM-007", "Alice Martin", "alice.example.com")

    # Act
    result = member.is_valid_email()

    # Assert
    assert result is False


def test_is_valid_email_rejects_domain_without_dot() -> None:
    # Arrange
    member = LibraryMember("MEM-008", "Alice Martin", "alice@example")

    # Act
    result = member.is_valid_email()

    # Assert
    assert result is False


def test_is_valid_email_rejects_extension_with_one_letter() -> None:
    # Arrange
    member = LibraryMember("MEM-009", "Alice Martin", "alice@example.c")

    # Act
    result = member.is_valid_email()

    # Assert
    assert result is False


def test_is_valid_email_rejects_consecutive_dots() -> None:
    # Arrange
    member = LibraryMember("MEM-010", "Alice Martin", "alice..martin@example.com")

    # Act
    result = member.is_valid_email()

    # Assert
    assert result is False


def test_is_valid_email_rejects_consecutive_domain_dots() -> None:
    # Arrange
    member = LibraryMember("MEM-011", "Alice Martin", "alice@example..com")

    # Act
    result = member.is_valid_email()

    # Assert
    assert result is False


def test_is_valid_email_rejects_hyphen_at_start_of_subdomain() -> None:
    # Arrange
    member = LibraryMember("MEM-012", "Alice Martin", "alice@-mail.example.com")

    # Act
    result = member.is_valid_email()

    # Assert
    assert result is False


def test_is_valid_email_rejects_hyphen_at_end_of_subdomain() -> None:
    # Arrange
    member = LibraryMember("MEM-013", "Alice Martin", "alice@mail-.example.com")

    # Act
    result = member.is_valid_email()

    # Assert
    assert result is False


def test_is_valid_email_rejects_whitespace() -> None:
    # Arrange
    member = LibraryMember("MEM-014", "Alice Martin", "alice martin@example.com")

    # Act
    result = member.is_valid_email()

    # Assert
    assert result is False
