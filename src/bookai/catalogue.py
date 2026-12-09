from decimal import Decimal


class LivreInconnuError(Exception):
    pass


# Faux accès base de données : ces prix sont en dur, à remplacer par une vraie requête.
_PRIX_EN_BASE: dict[str, Decimal] = {
    "111": Decimal("12.50"),
    "222": Decimal("9.90"),
    "333": Decimal("15.00"),
}


def prix_du_livre(isbn: str) -> Decimal:
    if isbn not in _PRIX_EN_BASE:
        raise LivreInconnuError(isbn)
    return _PRIX_EN_BASE[isbn]
