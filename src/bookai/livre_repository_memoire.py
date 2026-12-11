"""Fake du Repository : un dictionnaire de copies, comme SQLite rend des lignes neuves (bloc 10)."""

import copy
from collections.abc import Sequence

from bookai.book import Book
from bookai.livre_repository import LivreAbsent, LivreDejaPresent, PersistanceIndisponible
from bookai.resultat import Err, Ok, Resultat


class LivreRepositoryEnMemoire:
    def __init__(self) -> None:
        self._livres: dict[str, Book] = {}

    def ajouter(self, livre: Book) -> Resultat[Book, LivreDejaPresent | PersistanceIndisponible]:
        if livre.isbn() in self._livres:
            return Err(LivreDejaPresent(livre.isbn()))
        self._livres[livre.isbn()] = copy.copy(livre)
        return Ok(copy.copy(livre))

    def trouver(self, isbn: str) -> Resultat[Book, LivreAbsent | PersistanceIndisponible]:
        livre = self._livres.get(isbn)
        return Err(LivreAbsent(isbn)) if livre is None else Ok(copy.copy(livre))

    def lister(self) -> Resultat[Sequence[Book], PersistanceIndisponible]:
        return Ok(tuple(copy.copy(self._livres[isbn]) for isbn in sorted(self._livres)))

    def mettre_a_jour(self, livre: Book) -> Resultat[Book, LivreAbsent | PersistanceIndisponible]:
        if livre.isbn() not in self._livres:
            return Err(LivreAbsent(livre.isbn()))
        self._livres[livre.isbn()] = copy.copy(livre)
        return Ok(copy.copy(livre))

    def supprimer(self, isbn: str) -> Resultat[None, LivreAbsent | PersistanceIndisponible]:
        if isbn not in self._livres:
            return Err(LivreAbsent(isbn))
        del self._livres[isbn]
        return Ok(None)
