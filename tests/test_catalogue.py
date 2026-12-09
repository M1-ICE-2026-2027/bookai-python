from decimal import Decimal

import pytest

from bookai.catalogue import LivreInconnuError, ajouter_livre, prix_du_livre


def test_prix_du_livre_returns_price_stored_for_isbn() -> None:
    assert prix_du_livre("111") == Decimal("12.50")


def test_prix_du_livre_raises_for_unknown_isbn() -> None:
    with pytest.raises(LivreInconnuError):
        prix_du_livre("999")


def test_prix_du_livre_returns_price_added_in_database() -> None:
    ajouter_livre("777", Decimal("4.20"))

    assert prix_du_livre("777") == Decimal("4.20")
