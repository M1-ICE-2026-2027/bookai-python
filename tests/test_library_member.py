from decimal import Decimal

import pytest

from bookai.book import Book
from bookai.catalogue import LivreInconnuError
from bookai.library_member import LibraryMember
from bookai.valeurs import Isbn, MemberId

# Règle : chaque livre emprunté ajoute son prix (prix_du_livre), plus une taxe égale
# à l'inverse du total courant, arrondie au centime (0 quand le total vaut encore 0).


def make_member() -> LibraryMember:
    return LibraryMember(MemberId("m1"), "Alice", "alice@example.com")


def make_book(isbn: str) -> Book:
    return Book("Titre", "Auteur", 2000, Isbn(isbn))


def test_calculator_without_borrowed_books_is_zero() -> None:
    member = make_member()

    assert member.calculator() == Decimal("0")


def test_calculator_first_book_costs_its_price_with_no_tax() -> None:
    # total = 0 : la taxe vaut 0, donc 0 + 12.50 = 12.50
    member = make_member()
    member.borrow_book(make_book("111"))

    assert member.calculator() == Decimal("12.50")


def test_calculator_second_book_adds_its_price_and_tax_on_first_total() -> None:
    # après le 1er livre, total = 12.50 ; taxe = 1/12.50 = 0.08 ; total = 12.50 + 9.90 + 0.08
    member = make_member()
    member.borrow_book(make_book("111"))
    member.borrow_book(make_book("222"))

    assert member.calculator() == Decimal("22.48")


def test_calculator_third_book_rounds_tax_to_cents() -> None:
    # après le 2e livre, total = 22.48 ; taxe = 1/22.48 = 0.0444… -> 0.04
    # troisième livre : 22.48 + 15.00 + 0.04 = 37.52
    member = make_member()
    member.borrow_book(make_book("111"))
    member.borrow_book(make_book("222"))
    member.borrow_book(make_book("333"))

    assert member.calculator() == Decimal("37.52")


def test_calculator_unknown_isbn_raises() -> None:
    member = make_member()
    member.borrow_book(make_book("999"))

    with pytest.raises(LivreInconnuError):
        member.calculator()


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
