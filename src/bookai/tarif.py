"""Règles de tarification extraites de `LibraryMember` (bloc 5)."""

from collections.abc import Sequence
from decimal import ROUND_HALF_UP, Decimal

from bookai.book import Book
from bookai.catalogue import Catalogue

CENT = Decimal("0.01")
PRIX_PAR_LIVRE = Decimal(2)
NB_LIVRES_SANS_REMISE = 3
FACTEUR_LIVRE_APRES_REMISE = Decimal("0.5")


class CalculateurDePrix:
    def __init__(self, catalogue: Catalogue) -> None:
        self._catalogue = catalogue

    def total(self, livres: Sequence[Book]) -> Decimal:
        total = Decimal("0")
        for livre in livres:
            # au prix se rajoute une taxe égale à l'inverse du total, arrondie au centime
            taxe = Decimal(0) if total == 0 else (1 / total).quantize(CENT, ROUND_HALF_UP)
            total = total + self._catalogue.prix_du_livre(livre.isbn()) + taxe
        return total


def total_avec_remise(livres: Sequence[Book]) -> Decimal:
    """Règle inventée pour l'exercice : 3 livres à 2 EUR, les suivants à moitié prix."""
    total = Decimal("0")
    for index, _livre in enumerate(livres):
        if index < NB_LIVRES_SANS_REMISE:
            total = total + PRIX_PAR_LIVRE
        else:
            total = total + PRIX_PAR_LIVRE * FACTEUR_LIVRE_APRES_REMISE
    return total.quantize(CENT, ROUND_HALF_UP)
