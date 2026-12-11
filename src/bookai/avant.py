from decimal import ROUND_HALF_UP, Decimal
from typing import Protocol

from bookai.panier import CENT, PRIX_MAX, Isbn


class IsbnInvalideError(ValueError):
    pass


class PrixTropEleveError(ValueError):
    pass


class Catalogue(Protocol):
    def prix_du_livre(self, isbn: Isbn) -> Decimal: ...


def prix_de_la_saisie(catalogue: Catalogue, saisie: str) -> Decimal:
    texte = saisie.strip()
    if not texte.isdigit():
        raise IsbnInvalideError(saisie)
    prix = catalogue.prix_du_livre(Isbn(texte))  # peut lever LivreInconnuError
    prix = prix.quantize(CENT, ROUND_HALF_UP)
    if prix > PRIX_MAX:
        raise PrixTropEleveError(prix)
    return prix
