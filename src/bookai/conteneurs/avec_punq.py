"""La racine de composition avec `punq` : le conteneur lit les annotations de type de `__init__`."""

import sqlite3

import punq

from bookai.catalogue import Catalogue
from bookai.catalogue_sqlite import CatalogueSqlite
from bookai.emprunter_un_livre import EmprunterUnLivre
from bookai.livre_repository import LivreRepository
from bookai.livre_repository_sqlite import LivreRepositorySqlite
from bookai.tarif import CalculateurDePrix


def creer_conteneur(chemin: str = ":memory:") -> punq.Container:
    conteneur = punq.Container()
    conteneur.register(
        sqlite3.Connection, factory=lambda: sqlite3.connect(chemin), scope=punq.Scope.singleton
    )
    conteneur.register(Catalogue, CatalogueSqlite, scope=punq.Scope.singleton)
    conteneur.register(CalculateurDePrix)
    conteneur.register(LivreRepository, LivreRepositorySqlite, scope=punq.Scope.singleton)
    conteneur.register(EmprunterUnLivre)
    return conteneur
