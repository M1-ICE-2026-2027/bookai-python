"""Adaptateur SQLite du catalogue : le seul module qui connaît `sqlite3` (blocs 7 et 8)."""

import sqlite3
from decimal import Decimal

from bookai.catalogue import LivreInconnuError


class CatalogueSqlite:
    # SQLite ne connaît pas Decimal : les prix sont stockés en texte, sans perte de précision.
    def __init__(self, connexion: sqlite3.Connection) -> None:
        self._connexion = connexion
        self._connexion.execute(
            "CREATE TABLE IF NOT EXISTS livre (isbn TEXT PRIMARY KEY, prix TEXT NOT NULL)"
        )

    def ajouter_livre(self, isbn: str, prix: Decimal) -> None:
        self._connexion.execute("INSERT INTO livre (isbn, prix) VALUES (?, ?)", (isbn, str(prix)))

    def prix_du_livre(self, isbn: str) -> Decimal:
        ligne = self._connexion.execute("SELECT prix FROM livre WHERE isbn = ?", (isbn,)).fetchone()
        if ligne is None:
            raise LivreInconnuError(isbn)
        return Decimal(ligne[0])


def creer_catalogue(chemin: str = ":memory:") -> CatalogueSqlite:
    return CatalogueSqlite(sqlite3.connect(chemin))
