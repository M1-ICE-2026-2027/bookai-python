from collections.abc import Sequence
from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal
from typing import Protocol

from bookai.book import Book

CENT = Decimal("0.01")


class LivreInconnuError(LookupError):
    """Un livre emprunté est absent du catalogue : les données sont incohérentes."""

    def __init__(self, isbn: str) -> None:
        super().__init__(f"livre inconnu : {isbn}")
        self.isbn = isbn


@dataclass(frozen=True)
class Trouve:
    prix: Decimal


@dataclass(frozen=True)
class Inconnu:
    isbn: str


ResultatPrix = Trouve | Inconnu


class Catalogue(Protocol):
    def chercher_prix(self, isbn: str) -> ResultatPrix: ...


class CatalogueEnMemoire:
    def __init__(self, prix: dict[str, Decimal]) -> None:
        self._prix = dict(prix)

    def chercher_prix(self, isbn: str) -> ResultatPrix:
        if isbn in self._prix:
            return Trouve(self._prix[isbn])
        return Inconnu(isbn)


class CalculateurDePrix:
    def __init__(self, catalogue: Catalogue) -> None:
        self._catalogue = catalogue

    def _prix(self, isbn: str) -> Decimal:
        match self._catalogue.chercher_prix(isbn):
            case Trouve(prix):
                return prix
            case Inconnu(inconnu):
                raise LivreInconnuError(inconnu)

    def total(self, livres: Sequence[Book]) -> Decimal:
        total = Decimal("0")
        for livre in livres:
            taxe = Decimal(0) if total == 0 else (1 / total).quantize(CENT, ROUND_HALF_UP)
            total = total + self._prix(livre.isbn()) + taxe
        return total
