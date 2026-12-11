"""Cas d'usage : le repository est injecté par le constructeur (blocs 7 et 8)."""

from bookai.catalogue import LivreInconnuError
from bookai.livre_repository import LivreRepository


class EmprunterUnLivre:
    def __init__(self, livres: LivreRepository) -> None:  # injection par le constructeur
        self._livres = livres

    def executer(self, isbn: str) -> None:
        livre = self._livres.trouver(isbn)
        if livre is None:
            raise LivreInconnuError(isbn)
        livre.borrow()
        self._livres.mettre_a_jour(livre)
