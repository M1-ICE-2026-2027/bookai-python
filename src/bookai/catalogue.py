"""Le port du catalogue : ce dont le calcul de prix a besoin (bloc 8)."""

from decimal import Decimal
from typing import Protocol


class LivreInconnuError(Exception):
    pass


class Catalogue(Protocol):
    """Ce dont le calcul de prix a besoin : donner le prix d'un livre."""

    def prix_du_livre(self, isbn: str) -> Decimal: ...
