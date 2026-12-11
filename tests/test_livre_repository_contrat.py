"""Test de contrat du Repository : le même jeu de tests sur le fake et sur SQLite (bloc 10)."""

import sqlite3
from collections.abc import Callable

import pytest

from bookai.book import Book
from bookai.catalogue import LivreInconnuError
from bookai.emprunter_un_livre import EmprunterUnLivre
from bookai.livre_repository import LivreDejaPresentError, LivreRepository
from bookai.livre_repository_memoire import LivreRepositoryEnMemoire
from bookai.livre_repository_sqlite import LivreRepositorySqlite


def fabrique_en_memoire() -> LivreRepository:
    return LivreRepositoryEnMemoire()


def fabrique_sqlite() -> LivreRepository:
    return LivreRepositorySqlite(sqlite3.connect(":memory:"))


@pytest.fixture(params=[fabrique_en_memoire, fabrique_sqlite], ids=["fake", "sqlite"])
def livres(request: pytest.FixtureRequest) -> LivreRepository:
    fabrique: Callable[[], LivreRepository] = request.param
    return fabrique()


def dune() -> Book:
    return Book("Dune", "Herbert", 1965, "111")


def test_retrouve_le_livre_ajoute(livres: LivreRepository) -> None:
    livres.ajouter(dune())

    trouve = livres.trouver("111")

    assert trouve is not None
    assert (trouve.title(), trouve.author(), trouve.year(), trouve.is_available()) == (
        "Dune",
        "Herbert",
        1965,
        True,
    )


def test_isbn_absent_rend_none(livres: LivreRepository) -> None:
    assert livres.trouver("999") is None


def test_ajouter_deux_fois_le_meme_isbn_leve_une_erreur(livres: LivreRepository) -> None:
    livres.ajouter(dune())

    with pytest.raises(LivreDejaPresentError, match="111"):
        livres.ajouter(dune())


def test_lister_rend_les_livres_par_isbn(livres: LivreRepository) -> None:
    livres.ajouter(Book("B", "x", 2000, "222"))
    livres.ajouter(dune())

    assert [livre.isbn() for livre in livres.lister()] == ["111", "222"]


def test_mettre_a_jour_conserve_l_etat(livres: LivreRepository) -> None:
    livres.ajouter(dune())
    livre = livres.trouver("111")
    assert livre is not None
    livre.borrow()

    livres.mettre_a_jour(livre)

    relu = livres.trouver("111")
    assert relu is not None
    assert not relu.is_available()


def test_modifier_sans_mettre_a_jour_ne_change_rien(livres: LivreRepository) -> None:
    # Détecte un fake qui rend la même instance : SQLite relit une ligne neuve.
    livres.ajouter(dune())
    livre = livres.trouver("111")
    assert livre is not None

    livre.borrow()

    relu = livres.trouver("111")
    assert relu is not None
    assert relu.is_available()


def test_supprimer(livres: LivreRepository) -> None:
    livres.ajouter(dune())

    livres.supprimer("111")

    assert livres.trouver("111") is None


def test_supprimer_un_livre_absent_leve_une_erreur(livres: LivreRepository) -> None:
    with pytest.raises(LivreInconnuError, match="999"):
        livres.supprimer("999")


def test_mettre_a_jour_un_livre_absent_leve_une_erreur(livres: LivreRepository) -> None:
    with pytest.raises(LivreInconnuError, match="111"):
        livres.mettre_a_jour(dune())


# Le cas d'usage reçoit le repository : unitaire social avec le fake, intégration avec SQLite.


def test_emprunter_un_livre(livres: LivreRepository) -> None:
    livres.ajouter(dune())

    EmprunterUnLivre(livres).executer("111")

    relu = livres.trouver("111")
    assert relu is not None
    assert not relu.is_available()


def test_emprunter_un_livre_inconnu(livres: LivreRepository) -> None:
    with pytest.raises(LivreInconnuError):
        EmprunterUnLivre(livres).executer("999")
