from decimal import Decimal

from bookai.book import Book
from bookai.library_member import LibraryMember

# Règle : chaque livre emprunté ajoute 2 EUR, plus une taxe égale à l'inverse
# du total courant, arrondie au centime (0 quand le total vaut encore 0).


def make_member() -> LibraryMember:
    return LibraryMember("m1", "Alice", "alice@example.com")


def make_book(isbn: str) -> Book:
    return Book("Titre", "Auteur", 2000, isbn)


def test_calculator_without_borrowed_books_is_zero() -> None:
    member = make_member()

    assert member.calculator() == Decimal("0")


def test_calculator_first_book_costs_2_with_no_tax() -> None:
    # total = 0 : la taxe vaut 0, donc 0 + 2 = 2
    member = make_member()
    member.borrow_book(make_book("111"))

    assert member.calculator() == Decimal("2")


def test_calculator_second_book_adds_2_and_tax_on_first_total() -> None:
    # après le 1er livre, total = 2 ; taxe = 1/2 = 0.50 ; total = 2 + 2 + 0.50
    member = make_member()
    member.borrow_book(make_book("111"))
    member.borrow_book(make_book("222"))

    assert member.calculator() == Decimal("4.50")


def test_calculator_third_book_rounds_tax_to_cents() -> None:
    # après le 2e livre, total = 4.50 ; taxe = 1/4.50 = 0.2222… -> 0.22
    # troisième livre : 4.50 + 2 + 0.22 = 6.72
    member = make_member()
    member.borrow_book(make_book("111"))
    member.borrow_book(make_book("222"))
    member.borrow_book(make_book("333"))

    assert member.calculator() == Decimal("6.72")


def test_calculator_fourth_book_rounds_tax_to_cents() -> None:
    # après le 3e livre, total = 6.72 ; taxe = 1/6.72 = 0.1488… -> 0.15
    # quatrième livre : 6.72 + 2 + 0.15 = 8.87
    member = make_member()
    member.borrow_book(make_book("111"))
    member.borrow_book(make_book("222"))
    member.borrow_book(make_book("333"))
    member.borrow_book(make_book("444"))

    assert member.calculator() == Decimal("8.87")


# Règle inventée pour l'exercice : les 3 premiers livres coûtent 2 EUR,
# chaque livre suivant coûte moitié prix (1 EUR). Pas de taxe ici.


def test_prix_avec_remise_without_borrowed_books_is_zero() -> None:
    member = make_member()

    assert member.prix_avec_remise() == Decimal("0")


def test_prix_avec_remise_three_books_full_price() -> None:
    member = make_member()
    for isbn in ("111", "222", "333"):
        member.borrow_book(make_book(isbn))

    assert member.prix_avec_remise() == Decimal("6")


def test_prix_avec_remise_fourth_book_is_half_price() -> None:
    member = make_member()
    for isbn in ("111", "222", "333", "444"):
        member.borrow_book(make_book(isbn))

    assert member.prix_avec_remise() == Decimal("7")


def test_prix_avec_remise_fifth_book_is_half_price() -> None:
    member = make_member()
    for isbn in ("111", "222", "333", "444", "555"):
        member.borrow_book(make_book(isbn))

    assert member.prix_avec_remise() == Decimal("8")
