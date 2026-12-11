"""Test de contrat du Repository : le même jeu de tests sur le fake et sur SQLite (bloc 10)."""

import sqlite3
from collections.abc import Callable

import pytest

from bookai.book import Book
from bookai.emprunter_un_livre import EmprunterUnLivre
from bookai.livre_repository import (
    LivreAbsent,
    LivreDejaPresent,
    LivreRepository,
    PersistanceIndisponible,
)
from bookai.livre_repository_memoire import LivreRepositoryEnMemoire
from bookai.livre_repository_sqlite import LivreRepositorySqlite, creer_schema
from bookai.resultat import Err, Ok


def fabrique_en_memoire() -> LivreRepository:
    return LivreRepositoryEnMemoire()


def fabrique_sqlite() -> LivreRepository:
    connexion = sqlite3.connect(":memory:")
    assert isinstance(creer_schema(connexion), Ok)
    return LivreRepositorySqlite(connexion)


@pytest.fixture(params=[fabrique_en_memoire, fabrique_sqlite], ids=["fake", "sqlite"])
def livres(request: pytest.FixtureRequest) -> LivreRepository:
    fabrique: Callable[[], LivreRepository] = request.param
    return fabrique()


def dune() -> Book:
    return Book("Dune", "Herbert", 1965, "111")


def test_retrouve_le_livre_ajoute(livres: LivreRepository) -> None:
    livres.ajouter(dune())

    trouve = livres.trouver("111")

    assert isinstance(trouve, Ok)
    livre = trouve.valeur
    assert (livre.title(), livre.author(), livre.year(), livre.is_available()) == (
        "Dune",
        "Herbert",
        1965,
        True,
    )


def test_ajouter_rend_le_livre_ajoute(livres: LivreRepository) -> None:
    resultat = livres.ajouter(dune())

    assert isinstance(resultat, Ok)
    assert resultat.valeur.isbn() == "111"


def test_isbn_absent_rend_une_erreur(livres: LivreRepository) -> None:
    assert livres.trouver("999") == Err(LivreAbsent("999"))


def test_ajouter_deux_fois_le_meme_isbn_rend_une_erreur(livres: LivreRepository) -> None:
    livres.ajouter(dune())

    assert livres.ajouter(dune()) == Err(LivreDejaPresent("111"))


def test_lister_rend_les_livres_par_isbn(livres: LivreRepository) -> None:
    livres.ajouter(Book("B", "x", 2000, "222"))
    livres.ajouter(dune())

    resultat = livres.lister()

    assert isinstance(resultat, Ok)
    assert [livre.isbn() for livre in resultat.valeur] == ["111", "222"]


def test_mettre_a_jour_conserve_l_etat(livres: LivreRepository) -> None:
    livres.ajouter(dune())
    trouve = livres.trouver("111")
    assert isinstance(trouve, Ok)
    trouve.valeur.borrow()

    livres.mettre_a_jour(trouve.valeur)

    relu = livres.trouver("111")
    assert isinstance(relu, Ok)
    assert not relu.valeur.is_available()


def test_mettre_a_jour_rend_le_livre_modifie(livres: LivreRepository) -> None:
    livres.ajouter(dune())
    trouve = livres.trouver("111")
    assert isinstance(trouve, Ok)
    trouve.valeur.borrow()

    resultat = livres.mettre_a_jour(trouve.valeur)

    assert isinstance(resultat, Ok)
    assert not resultat.valeur.is_available()


def test_modifier_sans_mettre_a_jour_ne_change_rien(livres: LivreRepository) -> None:
    # Détecte un fake qui rend la même instance : SQLite relit une ligne neuve.
    livres.ajouter(dune())
    trouve = livres.trouver("111")
    assert isinstance(trouve, Ok)

    trouve.valeur.borrow()

    relu = livres.trouver("111")
    assert isinstance(relu, Ok)
    assert relu.valeur.is_available()


def test_supprimer(livres: LivreRepository) -> None:
    livres.ajouter(dune())

    assert livres.supprimer("111") == Ok(None)

    assert livres.trouver("111") == Err(LivreAbsent("111"))


def test_supprimer_un_livre_absent_rend_une_erreur(livres: LivreRepository) -> None:
    assert livres.supprimer("999") == Err(LivreAbsent("999"))


def test_mettre_a_jour_un_livre_absent_rend_une_erreur(livres: LivreRepository) -> None:
    assert livres.mettre_a_jour(dune()) == Err(LivreAbsent("111"))


# Le cas d'usage reçoit le repository : unitaire social avec le fake, intégration avec SQLite.


def test_emprunter_un_livre(livres: LivreRepository) -> None:
    livres.ajouter(dune())

    resultat = EmprunterUnLivre(livres).executer("111")

    assert isinstance(resultat, Ok)
    assert not resultat.valeur.is_available()
    relu = livres.trouver("111")
    assert isinstance(relu, Ok)
    assert not relu.valeur.is_available()


def test_emprunter_un_livre_inconnu(livres: LivreRepository) -> None:
    assert EmprunterUnLivre(livres).executer("999") == Err(LivreAbsent("999"))


# Une panne de l'infrastructure devient une valeur, jamais une exception.


def test_base_fermee_rend_persistance_indisponible() -> None:
    connexion = sqlite3.connect(":memory:")
    creer_schema(connexion)
    depot = LivreRepositorySqlite(connexion)
    connexion.close()

    resultat = depot.lister()

    assert isinstance(resultat, Err)
    assert isinstance(resultat.erreur, PersistanceIndisponible)
