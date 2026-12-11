"""Les trois racines de composition avec un conteneur donnent le même calcul (bloc 7)."""

from decimal import Decimal

from bookai.book import Book
from bookai.catalogue import Catalogue
from bookai.catalogue_memoire import CatalogueEnMemoire
from bookai.catalogue_sqlite import CatalogueSqlite
from bookai.conteneurs import avec_punq, avec_wireup
from bookai.conteneurs.avec_dependency_injector import creer_application
from bookai.emprunter_un_livre import EmprunterUnLivre
from bookai.livre_repository import LivreRepository
from bookai.livre_repository_memoire import LivreRepositoryEnMemoire
from bookai.resultat import Ok
from bookai.tarif import CalculateurDePrix


def livre(isbn: str) -> Book:
    return Book("Titre", "Auteur", 2000, isbn)


def test_dependency_injector_assemble_le_calculateur() -> None:
    calculateur = creer_application().calculateur()

    assert calculateur.total([livre("111"), livre("222")]) == Decimal("22.48")


def test_dependency_injector_garde_une_seule_connexion_et_un_calculateur_neuf() -> None:
    application = creer_application()

    assert application.catalogue() is application.catalogue()
    assert application.calculateur() is not application.calculateur()


def test_punq_assemble_le_calculateur() -> None:
    conteneur = avec_punq.creer_conteneur()
    catalogue = conteneur.resolve(Catalogue)
    assert isinstance(catalogue, CatalogueSqlite)
    catalogue.ajouter_livre("111", Decimal("12.50"))

    calculateur = conteneur.resolve(CalculateurDePrix)

    assert calculateur.total([livre("111")]) == Decimal("12.50")


def test_punq_substitue_une_autre_implementation_pour_un_test() -> None:
    conteneur = avec_punq.creer_conteneur()
    conteneur.register(Catalogue, CatalogueEnMemoire)

    calculateur = conteneur.resolve(CalculateurDePrix)

    assert isinstance(conteneur.resolve(Catalogue), CatalogueEnMemoire)
    assert calculateur.total([]) == Decimal("0")


def test_wireup_singleton_et_scoped() -> None:
    conteneur = avec_wireup.creer_conteneur()

    with conteneur.enter_scope() as requete1, conteneur.enter_scope() as requete2:
        assert requete1.get(Catalogue) is requete2.get(Catalogue)
        assert requete1.get(CalculateurDePrix) is requete1.get(CalculateurDePrix)
        assert requete1.get(CalculateurDePrix) is not requete2.get(CalculateurDePrix)


def test_punq_injecte_le_repository_dans_le_cas_d_usage() -> None:
    conteneur = avec_punq.creer_conteneur()
    conteneur.resolve(LivreRepository).ajouter(livre("111"))

    conteneur.resolve(EmprunterUnLivre).executer("111")

    relu = conteneur.resolve(LivreRepository).trouver("111")
    assert isinstance(relu, Ok)
    assert not relu.valeur.is_available()


def test_punq_substitue_le_repository_par_le_fake() -> None:
    conteneur = avec_punq.creer_conteneur()
    conteneur.register(LivreRepository, LivreRepositoryEnMemoire)

    assert isinstance(conteneur.resolve(LivreRepository), LivreRepositoryEnMemoire)
