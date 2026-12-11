"""Fake du Repository : un dictionnaire de copies, comme SQLite rend des lignes neuves (bloc 10)."""

import copy
from collections.abc import Sequence

from bookai.book import Book
from bookai.catalogue import LivreInconnuError
from bookai.livre_repository import LivreDejaPresentError


class LivreRepositoryEnMemoire:
    def __init__(self) -> None:
        self._livres: dict[str, Book] = {}

    def ajouter(self, livre: Book) -> None:
        if livre.isbn() in self._livres:
            raise LivreDejaPresentError(livre.isbn())
        self._livres[livre.isbn()] = copy.copy(livre)

    def trouver(self, isbn: str) -> Book | None:
        livre = self._livres.get(isbn)
        return None if livre is None else copy.copy(livre)

    def lister(self) -> Sequence[Book]:
        return tuple(copy.copy(self._livres[isbn]) for isbn in sorted(self._livres))

    def mettre_a_jour(self, livre: Book) -> None:
        if livre.isbn() not in self._livres:
            raise LivreInconnuError(livre.isbn())
        self._livres[livre.isbn()] = copy.copy(livre)

    def supprimer(self, isbn: str) -> None:
        if isbn not in self._livres:
            raise LivreInconnuError(isbn)
        del self._livres[isbn]
