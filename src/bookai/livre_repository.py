"""Le port de persistance des livres : un Repository (bloc 8).

Aucune exception ne sort du port : chaque opération rend un `Resultat` (bloc 3).
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Protocol

from bookai.book import Book
from bookai.resultat import Resultat


@dataclass(frozen=True)
class LivreDejaPresent:
    isbn: str


@dataclass(frozen=True)
class LivreAbsent:
    isbn: str


@dataclass(frozen=True)
class PersistanceIndisponible:
    raison: str


class LivreRepository(Protocol):
    """Les livres du domaine, vus comme une collection.

    `ajouter` et `mettre_a_jour` rendent le livre enregistré.
    """

    def ajouter(
        self, livre: Book
    ) -> Resultat[Book, LivreDejaPresent | PersistanceIndisponible]: ...
    def trouver(self, isbn: str) -> Resultat[Book, LivreAbsent | PersistanceIndisponible]: ...
    def lister(self) -> Resultat[Sequence[Book], PersistanceIndisponible]: ...
    def mettre_a_jour(
        self, livre: Book
    ) -> Resultat[Book, LivreAbsent | PersistanceIndisponible]: ...
    def supprimer(self, isbn: str) -> Resultat[None, LivreAbsent | PersistanceIndisponible]: ...
