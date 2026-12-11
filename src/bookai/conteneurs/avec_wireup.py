"""Les durées de vie avec `wireup` : singleton, scoped (une portée par requête) et transient.

La durée de vie se déclare sur chaque fabrique. Le domaine reste sans décorateur.
"""

import sqlite3

import wireup
from wireup import injectable

from bookai.catalogue import Catalogue
from bookai.catalogue_sqlite import CatalogueSqlite
from bookai.tarif import CalculateurDePrix


@injectable(lifetime="singleton")
def connexion() -> sqlite3.Connection:
    return sqlite3.connect(":memory:")


@injectable(lifetime="singleton")
def catalogue(connexion: sqlite3.Connection) -> Catalogue:
    return CatalogueSqlite(connexion)


@injectable(lifetime="scoped")
def calculateur(catalogue: Catalogue) -> CalculateurDePrix:
    return CalculateurDePrix(catalogue)


def creer_conteneur() -> wireup.SyncContainer:
    return wireup.create_sync_container(injectables=[connexion, catalogue, calculateur])
