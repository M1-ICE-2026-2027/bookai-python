"""Adaptateur SQLite du Repository : schéma, SQL et correspondance ligne <-> objet (bloc 8).

Les erreurs de `sqlite3` sont traduites en valeurs : aucune exception ne franchit le port.
"""

import sqlite3
from collections.abc import Sequence

from bookai.book import Book
from bookai.livre_repository import LivreAbsent, LivreDejaPresent, PersistanceIndisponible
from bookai.resultat import Err, Ok, Resultat


def creer_schema(connexion: sqlite3.Connection) -> Resultat[None, PersistanceIndisponible]:
    try:
        connexion.execute(
            "CREATE TABLE IF NOT EXISTS fiche_livre ("
            "isbn TEXT PRIMARY KEY, titre TEXT NOT NULL, auteur TEXT NOT NULL, "
            "annee INTEGER NOT NULL, disponible INTEGER NOT NULL)"
        )
    except sqlite3.Error as erreur:
        return Err(PersistanceIndisponible(str(erreur)))
    return Ok(None)


class LivreRepositorySqlite:
    def __init__(self, connexion: sqlite3.Connection) -> None:
        self._connexion = connexion

    def ajouter(self, livre: Book) -> Resultat[Book, LivreDejaPresent | PersistanceIndisponible]:
        try:
            self._connexion.execute(
                "INSERT INTO fiche_livre VALUES (?, ?, ?, ?, ?)",
                (livre.isbn(), livre.title(), livre.author(), livre.year(), livre.is_available()),
            )
        except sqlite3.IntegrityError:
            return Err(LivreDejaPresent(livre.isbn()))
        except sqlite3.Error as erreur:
            return Err(PersistanceIndisponible(str(erreur)))
        return Ok(livre)

    def trouver(self, isbn: str) -> Resultat[Book, LivreAbsent | PersistanceIndisponible]:
        try:
            ligne = self._connexion.execute(
                "SELECT titre, auteur, annee, disponible FROM fiche_livre WHERE isbn = ?", (isbn,)
            ).fetchone()
        except sqlite3.Error as erreur:
            return Err(PersistanceIndisponible(str(erreur)))
        if ligne is None:
            return Err(LivreAbsent(isbn))
        return Ok(_en_livre(isbn, *ligne))

    def lister(self) -> Resultat[Sequence[Book], PersistanceIndisponible]:
        try:
            lignes = self._connexion.execute(
                "SELECT isbn, titre, auteur, annee, disponible FROM fiche_livre ORDER BY isbn"
            ).fetchall()
        except sqlite3.Error as erreur:
            return Err(PersistanceIndisponible(str(erreur)))
        return Ok(tuple(_en_livre(*ligne) for ligne in lignes))

    def mettre_a_jour(self, livre: Book) -> Resultat[Book, LivreAbsent | PersistanceIndisponible]:
        try:
            curseur = self._connexion.execute(
                "UPDATE fiche_livre SET titre = ?, auteur = ?, annee = ?, disponible = ? "
                "WHERE isbn = ?",
                (livre.title(), livre.author(), livre.year(), livre.is_available(), livre.isbn()),
            )
        except sqlite3.Error as erreur:
            return Err(PersistanceIndisponible(str(erreur)))
        return Err(LivreAbsent(livre.isbn())) if curseur.rowcount == 0 else Ok(livre)

    def supprimer(self, isbn: str) -> Resultat[None, LivreAbsent | PersistanceIndisponible]:
        try:
            curseur = self._connexion.execute("DELETE FROM fiche_livre WHERE isbn = ?", (isbn,))
        except sqlite3.Error as erreur:
            return Err(PersistanceIndisponible(str(erreur)))
        return Err(LivreAbsent(isbn)) if curseur.rowcount == 0 else Ok(None)


def _en_livre(isbn: str, titre: str, auteur: str, annee: int, disponible: int) -> Book:
    livre = Book(titre, auteur, annee, isbn)
    if not disponible:
        livre.borrow()
    return livre
