"""Tranche « emprunter un livre » : le handler accède directement à la persistance (bloc 12).

Aucun repository ne s'intercale. La tranche connaît la table `fiche_livre`.
"""

import sqlite3

from bookai.livre_repository import LivreAbsent
from bookai.resultat import Err, Ok, Resultat


def emprunter(connexion: sqlite3.Connection, isbn: str) -> Resultat[None, LivreAbsent]:
    ligne = connexion.execute(
        "SELECT disponible FROM fiche_livre WHERE isbn = ?", (isbn,)
    ).fetchone()
    if ligne is None:
        return Err(LivreAbsent(isbn))
    connexion.execute("UPDATE fiche_livre SET disponible = 0 WHERE isbn = ?", (isbn,))
    return Ok(None)
