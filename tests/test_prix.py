from decimal import Decimal

import pytest

from bookai.book import Book
from bookai.prix import (
    CalculateurDePrix,
    CatalogueEnMemoire,
    Inconnu,
    LivreInconnuError,
    Trouve,
)


def livre(isbn: str) -> Book:
    return Book("t", "a", 2020, isbn)


def test_chercher_prix_connu() -> None:
    catalogue = CatalogueEnMemoire({"111": Decimal("12.50")})
    assert catalogue.chercher_prix("111") == Trouve(Decimal("12.50"))


def test_chercher_prix_inconnu_est_un_resultat() -> None:
    catalogue = CatalogueEnMemoire({})
    assert catalogue.chercher_prix("999") == Inconnu("999")


def test_total_d_un_livre_connu() -> None:
    calculateur = CalculateurDePrix(CatalogueEnMemoire({"111": Decimal("12.50")}))
    assert calculateur.total([livre("111")]) == Decimal("12.50")


def test_total_avec_livre_inconnu_leve_une_erreur_avec_l_isbn() -> None:
    calculateur = CalculateurDePrix(CatalogueEnMemoire({}))
    with pytest.raises(LivreInconnuError, match="999") as info:
        calculateur.total([livre("999")])
    assert info.value.isbn == "999"
    assert isinstance(info.value, LookupError)
