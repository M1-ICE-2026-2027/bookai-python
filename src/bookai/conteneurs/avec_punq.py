"""La racine de composition avec `punq` : le conteneur lit les annotations de type de `__init__`."""

import sqlite3

import punq

from bookai.catalogue import Catalogue
from bookai.catalogue_sqlite import CatalogueSqlite
from bookai.tarif import CalculateurDePrix


def creer_conteneur(chemin: str = ":memory:") -> punq.Container:
    conteneur = punq.Container()
    conteneur.register(
        sqlite3.Connection, factory=lambda: sqlite3.connect(chemin), scope=punq.Scope.singleton
    )
    conteneur.register(Catalogue, CatalogueSqlite, scope=punq.Scope.singleton)
    conteneur.register(CalculateurDePrix)
    return conteneur
