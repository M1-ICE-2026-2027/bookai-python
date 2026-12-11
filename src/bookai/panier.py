from collections.abc import Sequence
from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal
from functools import reduce
from typing import NewType, Protocol

from bookai.resultat import Err, Ok, Resultat

CENT = Decimal("0.01")
PRIX_MAX = Decimal(100)

Isbn = NewType("Isbn", str)


@dataclass(frozen=True)
class IsbnInvalide:
    saisie: str


@dataclass(frozen=True)
class LivreInconnu:
    isbn: Isbn


@dataclass(frozen=True)
class PrixTropEleve:
    maximum: Decimal


type ErreurPanier = IsbnInvalide | LivreInconnu | PrixTropEleve


class Catalogue(Protocol):
    def chercher_prix(self, isbn: Isbn) -> Resultat[Decimal, LivreInconnu]: ...


def lire_isbn(saisie: str) -> Resultat[Isbn, IsbnInvalide]:
    texte = saisie.strip()
    if texte.isdigit():
        return Ok(Isbn(texte))
    return Err(IsbnInvalide(saisie))


def arrondi_au_centime(prix: Decimal) -> Decimal:
    return prix.quantize(CENT, ROUND_HALF_UP)


def prix_de_la_saisie(catalogue: Catalogue, saisie: str) -> Resultat[Decimal, ErreurPanier]:
    return (
        lire_isbn(saisie)
        .and_then(catalogue.chercher_prix)
        .map(arrondi_au_centime)
        .filter(lambda prix: prix <= PRIX_MAX, PrixTropEleve(PRIX_MAX))
    )


def total_du_panier(
    catalogue: Catalogue, saisies: Sequence[str]
) -> Resultat[Decimal, ErreurPanier]:
    def ajouter(
        total: Resultat[Decimal, ErreurPanier], saisie: str
    ) -> Resultat[Decimal, ErreurPanier]:
        return total.and_then(
            lambda somme: prix_de_la_saisie(catalogue, saisie).map(lambda prix: somme + prix)
        )

    return reduce(ajouter, saisies, Ok(Decimal(0)))


def code_erreur(erreur: ErreurPanier) -> int:
    match erreur:
        case IsbnInvalide(_):
            return 400
        case LivreInconnu(_):
            return 404
        case PrixTropEleve(_):
            return 422


def code_http(resultat: Resultat[Decimal, ErreurPanier]) -> int:
    match resultat:
        case Ok(_):
            return 200
        case Err(erreur):
            return code_erreur(erreur)
