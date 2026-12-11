"""Fake du catalogue : un vrai catalogue, sans base de données (bloc 10)."""

from decimal import Decimal

from bookai.catalogue import LivreInconnuError


class CatalogueEnMemoire:
    def __init__(self, prix: dict[str, Decimal] | None = None) -> None:
        self._prix = dict(prix or {})

    def ajouter_livre(self, isbn: str, prix: Decimal) -> None:
        self._prix[isbn] = prix

    def prix_du_livre(self, isbn: str) -> Decimal:
        if isbn not in self._prix:
            raise LivreInconnuError(isbn)
        return self._prix[isbn]
