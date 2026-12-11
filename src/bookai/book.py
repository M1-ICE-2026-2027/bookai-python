from dataclasses import dataclass

from bookai.resultat import Err, Ok, Resultat
from bookai.valeurs import Isbn, MemberId


@dataclass(frozen=True)
class Disponible:
    pass


@dataclass(frozen=True)
class Emprunte:
    par: MemberId


type Statut = Disponible | Emprunte


@dataclass(frozen=True)
class DejaEmprunte:
    isbn: Isbn
    par: MemberId


class Book:
    def __init__(self, title: str, author: str, year: int, isbn: Isbn) -> None:
        self._title = title
        self._author = author
        self._isbn = isbn
        self._year = year
        self._statut: Statut = Disponible()

    def title(self) -> str:
        return self._title

    def author(self) -> str:
        return self._author

    def year(self) -> int:
        return self._year

    def isbn(self) -> Isbn:
        return self._isbn

    def statut(self) -> Statut:
        return self._statut

    def is_available(self) -> bool:
        return isinstance(self._statut, Disponible)

    def emprunter(self, par: MemberId) -> Resultat[Emprunte, DejaEmprunte]:
        match self._statut:
            case Emprunte(detenteur):
                return Err(DejaEmprunte(self._isbn, detenteur))
            case Disponible():
                emprunt = Emprunte(par)
                self._statut = emprunt
                return Ok(emprunt)

    def return_book(self) -> None:
        self._statut = Disponible()
