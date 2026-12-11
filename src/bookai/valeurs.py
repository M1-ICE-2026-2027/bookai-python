from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from typing import NewType

from bookai.resultat import Err, Ok, Resultat

Isbn = NewType("Isbn", str)
MemberId = NewType("MemberId", str)


@dataclass(frozen=True)
class Prix:
    """Un montant en euros, fini et positif ou nul."""

    montant: Decimal

    def __post_init__(self) -> None:
        if not self.montant.is_finite() or self.montant < 0:
            raise ValueError(f"prix invalide : {self.montant}")

    def plus(self, autre: "Prix") -> "Prix":
        return Prix(self.montant + autre.montant)


@dataclass(frozen=True)
class PrixInvalide:
    saisie: str


def lire_prix(saisie: str) -> Resultat[Prix, PrixInvalide]:
    try:
        return Ok(Prix(Decimal(saisie)))
    except (InvalidOperation, ValueError):
        return Err(PrixInvalide(saisie))
