import sqlite3
from decimal import Decimal

from bookai.valeurs import Isbn, Prix


class LivreInconnuError(Exception):
    pass


# Base SQLite en mémoire : elle repart de zéro à chaque lancement du programme.
# SQLite ne connaît pas Decimal : les prix sont stockés en texte pour ne pas perdre de précision.
_CONNEXION = sqlite3.connect(":memory:")
_CONNEXION.execute("CREATE TABLE livre (isbn TEXT PRIMARY KEY, prix TEXT NOT NULL)")
_CONNEXION.executemany(
    "INSERT INTO livre (isbn, prix) VALUES (?, ?)",
    [("111", "12.50"), ("222", "9.90"), ("333", "15.00")],
)


def ajouter_livre(isbn: Isbn, prix: Prix) -> None:
    _CONNEXION.execute("INSERT INTO livre (isbn, prix) VALUES (?, ?)", (isbn, str(prix.montant)))


def prix_du_livre(isbn: Isbn) -> Decimal:
    ligne = _CONNEXION.execute("SELECT prix FROM livre WHERE isbn = ?", (isbn,)).fetchone()
    if ligne is None:
        raise LivreInconnuError(isbn)
    return Decimal(ligne[0])
