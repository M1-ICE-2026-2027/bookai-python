from decimal import Decimal

from bookai.panier import (
    PRIX_MAX,
    Catalogue,
    Isbn,
    IsbnInvalide,
    LivreInconnu,
    PrixTropEleve,
    code_http,
    prix_de_la_saisie,
    total_du_panier,
)
from bookai.resultat import Err, Ok, Resultat


class CatalogueEnMemoire:
    def __init__(self, prix: dict[str, Decimal]) -> None:
        self._prix = prix
        self.appels: list[Isbn] = []

    def chercher_prix(self, isbn: Isbn) -> Resultat[Decimal, LivreInconnu]:
        self.appels.append(isbn)
        if isbn in self._prix:
            return Ok(self._prix[isbn])
        return Err(LivreInconnu(isbn))


def catalogue() -> CatalogueEnMemoire:
    return CatalogueEnMemoire(
        {"111": Decimal("12.504"), "222": Decimal("9.90"), "333": Decimal("150")}
    )


def test_saisie_valide() -> None:
    assert prix_de_la_saisie(catalogue(), " 111 ") == Ok(Decimal("12.50"))


def test_saisie_invalide() -> None:
    assert prix_de_la_saisie(catalogue(), "abc") == Err(IsbnInvalide("abc"))


def test_livre_inconnu() -> None:
    assert prix_de_la_saisie(catalogue(), "999") == Err(LivreInconnu(Isbn("999")))


def test_prix_trop_eleve() -> None:
    assert prix_de_la_saisie(catalogue(), "333") == Err(PrixTropEleve(PRIX_MAX))


def test_total_du_panier() -> None:
    assert total_du_panier(catalogue(), ["111", "222"]) == Ok(Decimal("22.40"))


def test_total_s_arrete_a_la_premiere_erreur() -> None:
    c = catalogue()
    resultat = total_du_panier(c, ["111", "abc", "999"])
    assert resultat == Err(IsbnInvalide("abc"))
    assert c.appels == [Isbn("111")]


def test_catalogue_respecte_le_protocole() -> None:
    c: Catalogue = catalogue()
    assert c.chercher_prix(Isbn("222")) == Ok(Decimal("9.90"))


def test_code_http() -> None:
    assert code_http(Ok(Decimal(1))) == 200
    assert code_http(Err(IsbnInvalide("x"))) == 400
    assert code_http(Err(LivreInconnu(Isbn("9")))) == 404
    assert code_http(Err(PrixTropEleve(PRIX_MAX))) == 422
