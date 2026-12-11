"""Erreurs typées d'un panier et leur traduction en code HTTP (bloc 4, « match exhaustif »)."""

from dataclasses import dataclass
from decimal import Decimal
from typing import assert_never

from bookai.valeurs import Isbn


@dataclass(frozen=True)
class IsbnInvalide:
    saisie: str


@dataclass(frozen=True)
class LivreInconnu:
    isbn: Isbn


@dataclass(frozen=True)
class PrixTropEleve:
    prix: Decimal
    maximum: Decimal


type ErreurPanier = IsbnInvalide | LivreInconnu | PrixTropEleve


def code_avec_defaut(erreur: ErreurPanier) -> int:
    """Version à éviter : le cas par défaut désarme la vérification d'exhaustivité."""
    match erreur:
        case IsbnInvalide():
            return 400
        case LivreInconnu():
            return 404
        case _:
            return 500


def code_garde(erreur: ErreurPanier) -> int:
    """Ajouter une variante à `ErreurPanier` fait échouer `pyright` sur `assert_never`."""
    match erreur:
        case IsbnInvalide():
            return 400
        case LivreInconnu():
            return 404
        case PrixTropEleve():
            return 422
        case _:
            assert_never(erreur)
