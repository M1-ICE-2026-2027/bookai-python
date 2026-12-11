"""Le port de persistance des livres : un Repository (bloc 8)."""

from collections.abc import Sequence
from typing import Protocol

from bookai.book import Book


class LivreDejaPresentError(Exception):
    pass


class LivreRepository(Protocol):
    """Les livres du domaine, vus comme une collection.

    Erreurs : `ajouter` lève `LivreDejaPresentError` si l'ISBN existe ;
    `mettre_a_jour` et `supprimer` lèvent `LivreInconnuError` si l'ISBN est absent.
    """

    def ajouter(self, livre: Book) -> None: ...
    def trouver(self, isbn: str) -> Book | None: ...
    def lister(self) -> Sequence[Book]: ...
    def mettre_a_jour(self, livre: Book) -> None: ...
    def supprimer(self, isbn: str) -> None: ...
