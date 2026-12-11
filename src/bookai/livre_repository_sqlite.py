"""Adaptateur SQLite du Repository : schéma, SQL et correspondance ligne <-> objet (bloc 8)."""

import sqlite3
from collections.abc import Sequence

from bookai.book import Book
from bookai.catalogue import LivreInconnuError
from bookai.livre_repository import LivreDejaPresentError


class LivreRepositorySqlite:
    def __init__(self, connexion: sqlite3.Connection) -> None:
        self._connexion = connexion
        connexion.execute(
            "CREATE TABLE IF NOT EXISTS fiche_livre ("
            "isbn TEXT PRIMARY KEY, titre TEXT NOT NULL, auteur TEXT NOT NULL, "
            "annee INTEGER NOT NULL, disponible INTEGER NOT NULL)"
        )

    def ajouter(self, livre: Book) -> None:
        try:
            self._connexion.execute(
                "INSERT INTO fiche_livre VALUES (?, ?, ?, ?, ?)",
                (livre.isbn(), livre.title(), livre.author(), livre.year(), livre.is_available()),
            )
        except sqlite3.IntegrityError:
            raise LivreDejaPresentError(livre.isbn()) from None

    def trouver(self, isbn: str) -> Book | None:
        ligne = self._connexion.execute(
            "SELECT titre, auteur, annee, disponible FROM fiche_livre WHERE isbn = ?", (isbn,)
        ).fetchone()
        return None if ligne is None else _en_livre(isbn, *ligne)

    def lister(self) -> Sequence[Book]:
        lignes = self._connexion.execute(
            "SELECT isbn, titre, auteur, annee, disponible FROM fiche_livre ORDER BY isbn"
        ).fetchall()
        return tuple(_en_livre(*ligne) for ligne in lignes)

    def mettre_a_jour(self, livre: Book) -> None:
        curseur = self._connexion.execute(
            "UPDATE fiche_livre SET titre = ?, auteur = ?, annee = ?, disponible = ? "
            "WHERE isbn = ?",
            (livre.title(), livre.author(), livre.year(), livre.is_available(), livre.isbn()),
        )
        if curseur.rowcount == 0:
            raise LivreInconnuError(livre.isbn())

    def supprimer(self, isbn: str) -> None:
        curseur = self._connexion.execute("DELETE FROM fiche_livre WHERE isbn = ?", (isbn,))
        if curseur.rowcount == 0:
            raise LivreInconnuError(isbn)


def _en_livre(isbn: str, titre: str, auteur: str, annee: int, disponible: int) -> Book:
    livre = Book(titre, auteur, annee, isbn)
    if not disponible:
        livre.borrow()
    return livre
