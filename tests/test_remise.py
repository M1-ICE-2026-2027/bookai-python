from decimal import Decimal

from bookai.book import Book
from bookai.tarif import total_avec_remise

# Règle inventée pour l'exercice : les 3 premiers livres coûtent 2 EUR,
# chaque livre suivant coûte moitié prix (1 EUR). Pas de taxe ici.


def livres(nombre: int) -> list[Book]:
    return [Book("Titre", "Auteur", 2000, str(numero)) for numero in range(nombre)]


def test_total_avec_remise_sans_livre_est_zero() -> None:
    assert total_avec_remise(livres(0)) == Decimal("0")


def test_total_avec_remise_trois_livres_plein_tarif() -> None:
    assert total_avec_remise(livres(3)) == Decimal("6")


def test_total_avec_remise_quatrieme_livre_a_moitie_prix() -> None:
    assert total_avec_remise(livres(4)) == Decimal("7")


def test_total_avec_remise_cinquieme_livre_a_moitie_prix() -> None:
    assert total_avec_remise(livres(5)) == Decimal("8")
