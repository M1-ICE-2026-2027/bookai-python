"""La tranche VSA « emprunter » traverse le handler et une vraie base SQLite (bloc 12)."""

import sqlite3

import pytest

from bookai.book import Book
from bookai.catalogue import LivreInconnuError
from bookai.livre_repository_sqlite import LivreRepositorySqlite
from bookai.vsa.emprunter.handler import emprunter


def test_emprunter_marque_le_livre_indisponible() -> None:
    connexion = sqlite3.connect(":memory:")
    livres = LivreRepositorySqlite(connexion)  # crée la table lue par la tranche
    livres.ajouter(Book("Dune", "Herbert", 1965, "111"))

    emprunter(connexion, "111")

    relu = livres.trouver("111")
    assert relu is not None
    assert not relu.is_available()


def test_emprunter_un_livre_inconnu_leve_une_erreur() -> None:
    connexion = sqlite3.connect(":memory:")
    LivreRepositorySqlite(connexion)

    with pytest.raises(LivreInconnuError, match="999"):
        emprunter(connexion, "999")
