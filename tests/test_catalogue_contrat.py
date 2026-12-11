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
    with pytest.raises(LivreInconnuError):
        catalogue.prix_du_livre("999")


def test_isbn_inconnu_leve_une_erreur(catalogue: Catalogue) -> None:
    verifier_isbn_inconnu_leve_une_erreur(catalogue)
