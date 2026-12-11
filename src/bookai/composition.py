"""Racine de composition : le seul endroit qui assemble les objets (bloc 7)."""

from decimal import Decimal

from bookai.catalogue_sqlite import creer_catalogue
from bookai.tarif import CalculateurDePrix


def creer_calculateur(chemin: str = ":memory:") -> CalculateurDePrix:
    catalogue = creer_catalogue(chemin)
    for isbn, prix in (("111", "12.50"), ("222", "9.90"), ("333", "15.00")):
        catalogue.ajouter_livre(isbn, Decimal(prix))
    return CalculateurDePrix(catalogue)
