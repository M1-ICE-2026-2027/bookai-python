"""La tranche VSA « emprunter » traverse le handler et une vraie base SQLite (bloc 12)."""

import sqlite3

from bookai.book import Book
from bookai.livre_repository import LivreAbsent
from bookai.livre_repository_sqlite import LivreRepositorySqlite, creer_schema
from bookai.resultat import Err, Ok
from bookai.vsa.emprunter.handler import emprunter


def test_emprunter_marque_le_livre_indisponible() -> None:
    connexion = sqlite3.connect(":memory:")
    creer_schema(connexion)  # crée la table lue par la tranche
    livres = LivreRepositorySqlite(connexion)
    livres.ajouter(Book("Dune", "Herbert", 1965, "111"))

    assert emprunter(connexion, "111") == Ok(None)

    relu = livres.trouver("111")
    assert isinstance(relu, Ok)
    assert not relu.valeur.is_available()


def test_emprunter_un_livre_inconnu_rend_une_erreur() -> None:
    connexion = sqlite3.connect(":memory:")
    creer_schema(connexion)

    assert emprunter(connexion, "999") == Err(LivreAbsent("999"))
