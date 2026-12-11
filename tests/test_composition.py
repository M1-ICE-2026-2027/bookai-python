from decimal import Decimal

from bookai.book import Book
from bookai.composition import creer_calculateur


def test_application_assemblee_calcule_un_prix() -> None:
    calculateur = creer_calculateur()
    livres = [Book("T", "A", 2000, "111"), Book("T", "A", 2000, "222")]

    assert calculateur.total(livres) == Decimal("22.48")
