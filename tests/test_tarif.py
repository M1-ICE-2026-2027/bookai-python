from decimal import Decimal
from unittest.mock import create_autospec

import pytest

from bookai.book import Book
from bookai.catalogue import Catalogue, LivreInconnuError
from bookai.catalogue_memoire import CatalogueEnMemoire
from bookai.tarif import CalculateurDePrix


def livre(isbn: str) -> Book:
    return Book("Titre", "Auteur", 2000, isbn)


class CatalogueBouchon:
    """Stub : une réponse fixe, indépendante de l'ISBN."""

    def __init__(self, prix: str = "10") -> None:
        self._prix = Decimal(prix)

    def prix_du_livre(self, isbn: str) -> Decimal:
        return self._prix


class CatalogueEspion:
    """Spy : enregistre les appels pour les relire après."""

    def __init__(self) -> None:
        self.isbn_demandes: list[str] = []

    def prix_du_livre(self, isbn: str) -> Decimal:
        self.isbn_demandes.append(isbn)
        return Decimal("1")


def catalogue_de_reference() -> CatalogueEnMemoire:
    return CatalogueEnMemoire(
        {"111": Decimal("12.50"), "222": Decimal("9.90"), "333": Decimal("15.00")}
    )


# Tests solitaires : le catalogue est remplacé par une doublure.


def test_total_avec_bouchon_ne_depend_pas_des_isbn() -> None:
    calculateur = CalculateurDePrix(CatalogueBouchon())

    # 10 + (10 + 1/10) = 20.10
    assert calculateur.total([livre("a"), livre("b")]) == Decimal("20.10")


def test_total_interroge_le_catalogue_une_fois_par_livre_dans_l_ordre() -> None:
    espion = CatalogueEspion()

    CalculateurDePrix(espion).total([livre("a"), livre("b"), livre("c")])

    assert espion.isbn_demandes == ["a", "b", "c"]


def test_total_avec_mock_verifie_l_appel() -> None:
    catalogue = create_autospec(Catalogue, instance=True)
    catalogue.prix_du_livre.return_value = Decimal("5")

    assert CalculateurDePrix(catalogue).total([livre("x")]) == Decimal("5")
    catalogue.prix_du_livre.assert_called_once_with("x")


# Tests sociaux : vrai `Book`, vrai calcul, fake en mémoire.
# Règle : chaque livre ajoute son prix, plus une taxe égale à l'inverse du total courant,
# arrondie au centime (0 tant que le total vaut 0).


def test_total_sans_livre_est_zero() -> None:
    assert CalculateurDePrix(catalogue_de_reference()).total([]) == Decimal("0")


def test_total_premier_livre_sans_taxe() -> None:
    # total = 0 : la taxe vaut 0, donc 0 + 12.50 = 12.50
    calculateur = CalculateurDePrix(catalogue_de_reference())

    assert calculateur.total([livre("111")]) == Decimal("12.50")


def test_total_deuxieme_livre_ajoute_son_prix_et_la_taxe() -> None:
    # après le 1er livre, total = 12.50 ; taxe = 1/12.50 = 0.08 ; total = 12.50 + 9.90 + 0.08
    calculateur = CalculateurDePrix(catalogue_de_reference())

    assert calculateur.total([livre("111"), livre("222")]) == Decimal("22.48")


def test_total_troisieme_livre_arrondit_la_taxe_au_centime() -> None:
    # après le 2e livre, total = 22.48 ; taxe = 1/22.48 = 0.0444… -> 0.04
    # troisième livre : 22.48 + 15.00 + 0.04 = 37.52
    calculateur = CalculateurDePrix(catalogue_de_reference())

    assert calculateur.total([livre("111"), livre("222"), livre("333")]) == Decimal("37.52")


def test_total_isbn_inconnu_leve_une_erreur() -> None:
    calculateur = CalculateurDePrix(catalogue_de_reference())

    with pytest.raises(LivreInconnuError, match="999"):
        calculateur.total([livre("999")])


def test_total_arrondit_la_taxe_vers_le_haut_sur_une_egalite() -> None:
    # 1 / 8 = 0.125 : ROUND_HALF_UP donne 0.13, l'arrondi au pair donnerait 0.12
    calculateur = CalculateurDePrix(CatalogueBouchon("8"))

    assert calculateur.total([livre("a"), livre("b")]) == Decimal("16.13")
