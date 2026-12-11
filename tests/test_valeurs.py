from decimal import Decimal

import pytest

from bookai.resultat import Err, Ok
from bookai.valeurs import Prix, PrixInvalide, lire_prix


def test_prix_refuse_un_montant_negatif() -> None:
    with pytest.raises(ValueError, match="prix invalide"):
        Prix(Decimal("-0.01"))


def test_prix_accepte_zero() -> None:
    assert Prix(Decimal(0)).montant == Decimal(0)


def test_prix_refuse_un_montant_non_fini() -> None:
    with pytest.raises(ValueError, match="prix invalide"):
        Prix(Decimal("NaN"))


def test_plus_additionne_deux_prix() -> None:
    assert Prix(Decimal("1.50")).plus(Prix(Decimal("2.00"))) == Prix(Decimal("3.50"))


def test_lire_prix_valide() -> None:
    assert lire_prix("12.50") == Ok(Prix(Decimal("12.50")))


@pytest.mark.parametrize("saisie", ["abc", "-3", ""])
def test_lire_prix_invalide_rend_une_erreur(saisie: str) -> None:
    assert lire_prix(saisie) == Err(PrixInvalide(saisie))
