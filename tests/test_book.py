from bookai.book import Book, DejaEmprunte, Disponible, Emprunte
from bookai.library_member import LibraryMember
from bookai.resultat import Err, Ok
from bookai.valeurs import Isbn, MemberId


def make_book() -> Book:
    return Book("Dune", "Herbert", 1965, Isbn("111"))


def test_un_livre_neuf_est_disponible() -> None:
    assert make_book().statut() == Disponible()


def test_emprunter_un_livre_disponible() -> None:
    livre = make_book()

    assert livre.emprunter(MemberId("m1")) == Ok(Emprunte(MemberId("m1")))
    assert livre.statut() == Emprunte(MemberId("m1"))
    assert not livre.is_available()


def test_emprunter_un_livre_deja_emprunte_rend_une_erreur() -> None:
    livre = make_book()
    livre.emprunter(MemberId("m1"))

    assert livre.emprunter(MemberId("m2")) == Err(DejaEmprunte(Isbn("111"), MemberId("m1")))
    assert livre.statut() == Emprunte(MemberId("m1"))


def test_rendre_un_livre_le_remet_disponible() -> None:
    livre = make_book()
    livre.emprunter(MemberId("m1"))

    livre.return_book()

    assert livre.is_available()


def test_le_second_membre_ne_peut_pas_emprunter_le_meme_livre() -> None:
    livre = make_book()
    alice = LibraryMember(MemberId("m1"), "Alice", "alice@example.com")
    bob = LibraryMember(MemberId("m2"), "Bob", "bob@example.com")

    alice.borrow_book(livre)
    resultat = bob.borrow_book(livre)

    assert isinstance(resultat, Err)
    assert len(bob.borrowed_books()) == 0
    assert len(alice.borrowed_books()) == 1


def test_borrowed_books_rend_une_copie() -> None:
    livre = make_book()
    alice = LibraryMember(MemberId("m1"), "Alice", "alice@example.com")
    alice.borrow_book(livre)

    copie = alice.borrowed_books()

    alice.return_book(livre)
    assert len(copie) == 1
    assert len(alice.borrowed_books()) == 0
