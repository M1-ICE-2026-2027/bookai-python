"""Test de contrat : le même jeu de tests sur toutes les implémentations de `Catalogue`."""

from collections.abc import Callable
from decimal import Decimal

import pytest

from bookai.catalogue import Catalogue, LivreInconnuError
from bookai.catalogue_memoire import CatalogueEnMemoire
from bookai.catalogue_sqlite import CatalogueSqlite, creer_catalogue


def fabrique_en_memoire() -> CatalogueEnMemoire:
    return CatalogueEnMemoire()


def fabrique_sqlite() -> CatalogueSqlite:
    # une connexion neuve à chaque appel : plus d'état partagé entre les tests
    return creer_catalogue()


@pytest.fixture(params=[fabrique_en_memoire, fabrique_sqlite], ids=["fake", "sqlite"])
def catalogue(request: pytest.FixtureRequest) -> CatalogueEnMemoire | CatalogueSqlite:
    fabrique: Callable[[], CatalogueEnMemoire | CatalogueSqlite] = request.param
    return fabrique()


def test_retrouve_le_prix_ajoute(catalogue: CatalogueEnMemoire | CatalogueSqlite) -> None:
    catalogue.ajouter_livre("777", Decimal("4.20"))

    assert catalogue.prix_du_livre("777") == Decimal("4.20")


def verifier_isbn_inconnu_leve_une_erreur(catalogue: Catalogue) -> None:
    with pytest.raises(LivreInconnuError, match="999"):
        catalogue.prix_du_livre("999")


def test_isbn_inconnu_leve_une_erreur(catalogue: Catalogue) -> None:
    verifier_isbn_inconnu_leve_une_erreur(catalogue)


# Substitution (LSP) : la signature est respectée, le contrat ne l'est pas.


class CatalogueQuiTriche:
    """Rend 0 pour un ISBN inconnu au lieu de lever `LivreInconnuError`."""

    def __init__(self, prix: dict[str, Decimal]) -> None:
        self._prix = prix

    def prix_du_livre(self, isbn: str) -> Decimal:
        return self._prix.get(isbn, Decimal(0))


@pytest.mark.xfail(
    strict=True, reason="le tricheur viole le contrat : pyright l'accepte, ce test non"
)
def test_le_contrat_refuse_le_catalogue_qui_triche() -> None:
    verifier_isbn_inconnu_leve_une_erreur(CatalogueQuiTriche({}))
