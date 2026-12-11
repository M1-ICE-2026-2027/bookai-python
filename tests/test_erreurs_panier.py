from decimal import Decimal

from bookai.erreurs_panier import (
    IsbnInvalide,
    LivreInconnu,
    PrixTropEleve,
    code_avec_defaut,
    code_garde,
)
from bookai.valeurs import Isbn


def test_code_garde_traduit_chaque_erreur() -> None:
    assert code_garde(IsbnInvalide("abc")) == 400
    assert code_garde(LivreInconnu(Isbn("999"))) == 404
    assert code_garde(PrixTropEleve(Decimal(50), Decimal(40))) == 422


def test_code_avec_defaut_range_le_prix_trop_eleve_dans_le_cas_par_defaut() -> None:
    # Le défaut du `case _` : une erreur oubliée reçoit 500 sans que pyright le signale.
    assert code_avec_defaut(PrixTropEleve(Decimal(50), Decimal(40))) == 500
