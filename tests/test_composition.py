import sqlite3
from decimal import Decimal

from bookai.book import Book
from bookai.composition import creer_calculateur, creer_emprunt
from bookai.livre_repository_sqlite import LivreRepositorySqlite


def test_application_assemblee_calcule_un_prix() -> None:
    calculateur = creer_calculateur()
    livres = [Book("T", "A", 2000, "111"), Book("T", "A", 2000, "222")]

    assert calculateur.total(livres) == Decimal("22.48")


def test_application_assemblee_emprunte_un_livre() -> None:
    connexion = sqlite3.connect(":memory:")
    LivreRepositorySqlite(connexion).ajouter(Book("Dune", "Herbert", 1965, "111"))

    creer_emprunt(connexion).executer("111")

    relu = LivreRepositorySqlite(connexion).trouver("111")
    assert relu is not None
    assert not relu.is_available()
