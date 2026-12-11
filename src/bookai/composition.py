"""Racine de composition : le seul endroit qui assemble les objets (bloc 7)."""

import sqlite3
from decimal import Decimal

from bookai.catalogue_sqlite import creer_catalogue
from bookai.emprunter_un_livre import EmprunterUnLivre
from bookai.livre_repository import LivreRepository
from bookai.livre_repository_sqlite import LivreRepositorySqlite, creer_schema
from bookai.resultat import Err
from bookai.tarif import CalculateurDePrix


def creer_calculateur(chemin: str = ":memory:") -> CalculateurDePrix:
    catalogue = creer_catalogue(chemin)
    for isbn, prix in (("111", "12.50"), ("222", "9.90"), ("333", "15.00")):
        catalogue.ajouter_livre(isbn, Decimal(prix))
    return CalculateurDePrix(catalogue)


def creer_repository(connexion: sqlite3.Connection) -> LivreRepository:
    """Crée la table au démarrage. Une base inaccessible empêche l'application de démarrer."""
    match creer_schema(connexion):
        case Err(erreur):
            raise RuntimeError(f"base inaccessible : {erreur.raison}")
        case _:
            return LivreRepositorySqlite(connexion)


def creer_emprunt(connexion: sqlite3.Connection) -> EmprunterUnLivre:
    return EmprunterUnLivre(creer_repository(connexion))
