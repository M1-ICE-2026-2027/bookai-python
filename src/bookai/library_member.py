# pyright: reportUnusedCallResult=true
from collections.abc import Sequence
from decimal import ROUND_HALF_UP, Decimal

from bookai.book import Book, DejaEmprunte, Emprunte
from bookai.catalogue import prix_du_livre
from bookai.resultat import Ok, Resultat
from bookai.valeurs import MemberId

CENT = Decimal("0.01")
PRIX_PAR_LIVRE = Decimal(2)
NB_LIVRES_SANS_REMISE = 3
FACTEUR_LIVRE_APRES_REMISE = Decimal("0.5")


class LibraryMember:
    def __init__(self, member_id: MemberId, name: str, email: str) -> None:

        self._member_id = member_id
        self._name = name
        self._email = email
        self._borrowed_books: list[Book] = []

    def member_id(self) -> MemberId:

        return self._member_id

    def name(self) -> str:
        return self._name

    def email(self) -> str:
        return self._email

    def borrowed_books(self) -> Sequence[Book]:
        return tuple(self._borrowed_books)

    def borrow_book(self, book: Book) -> Resultat[Emprunte, DejaEmprunte]:
        resultat = book.emprunter(self._member_id)
        if isinstance(resultat, Ok):
            self._borrowed_books.append(book)
        return resultat

    def return_book(self, book: Book) -> None:
        self._borrowed_books.remove(book)
        book.return_book()

    def calculator(self) -> Decimal:
        total = Decimal("0")
        for book in self._borrowed_books:
            # au prix se rajoutera une taxe calculée sur l'inverse du total, arrondie au centime
            taxe = Decimal(0) if total == 0 else (1 / total).quantize(CENT, ROUND_HALF_UP)
            total = total + prix_du_livre(book.isbn()) + taxe
        return total

    def prix_avec_remise(self) -> Decimal:
        total = Decimal("0")
        for index, _book in enumerate(self._borrowed_books):
            if index < NB_LIVRES_SANS_REMISE:
                total = total + PRIX_PAR_LIVRE
            else:
                total = total + PRIX_PAR_LIVRE * FACTEUR_LIVRE_APRES_REMISE
        return total.quantize(CENT, ROUND_HALF_UP)
