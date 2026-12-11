"""Cas d'usage : le repository est injecté par le constructeur (blocs 7 et 8)."""

from bookai.book import Book
from bookai.livre_repository import LivreAbsent, LivreRepository, PersistanceIndisponible
from bookai.resultat import Resultat


class EmprunterUnLivre:
    def __init__(self, livres: LivreRepository) -> None:  # injection par le constructeur
        self._livres = livres

    def executer(self, isbn: str) -> Resultat[Book, LivreAbsent | PersistanceIndisponible]:
        return self._livres.trouver(isbn).and_then(self._emprunter)

    def _emprunter(self, livre: Book) -> Resultat[Book, LivreAbsent | PersistanceIndisponible]:
        livre.borrow()
        return self._livres.mettre_a_jour(livre)
