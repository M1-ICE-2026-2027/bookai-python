"""La racine de composition déclarée avec `dependency-injector` (conteneur déclaratif)."""

import sqlite3
from decimal import Decimal

from dependency_injector import containers, providers

from bookai.catalogue_sqlite import CatalogueSqlite
from bookai.tarif import CalculateurDePrix


class Application(containers.DeclarativeContainer):
    config = providers.Configuration()

    connexion = providers.Singleton(sqlite3.connect, config.chemin)  # une seule connexion
    catalogue = providers.Singleton(CatalogueSqlite, connexion)
    calculateur = providers.Factory(
        CalculateurDePrix, catalogue
    )  # un calculateur neuf à chaque appel


def creer_application(chemin: str = ":memory:") -> Application:
    application = Application()
    application.config.chemin.from_value(chemin)
    for isbn, prix in (("111", "12.50"), ("222", "9.90"), ("333", "15.00")):
        application.catalogue().ajouter_livre(isbn, Decimal(prix))
    return application
