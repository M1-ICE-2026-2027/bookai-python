# bookai

Gestion d'une bibliothèque en Python : livres (`Book`), membres (`LibraryMember`) et bibliothèque (`Library`).

utilisée pour faire les exercices présentés dans:
https://iblasquez.github.io/tuto-copilot-genai/fr/3_ProjetExistantSimple/


## Prérequis

- [uv](https://docs.astral.sh/uv/) (il installe aussi la bonne version de Python)

## Lancer le projet à la main

Depuis la racine du projet :

```bash
uv sync                      # installe les dépendances (une fois)
uv run pytest                # tests
uv run ruff check            # lint
uv run ruff format --check   # vérifie le format (sans --check : reformate)
uv run pyright               # vérification des types
uv build                     # build : wheel et sdist dans dist/
```

Tout enchaîner, comme la CI :

```bash
uv sync --locked && uv run ruff check && uv run ruff format --check \
  && uv run pyright && uv run pytest && uv build
```

## Outils

| Outil | Rôle |
|-------|------|
| pytest | exécute les tests du dossier `tests/` |
| ruff | lint et formatage |
| pyright | vérifie les annotations de types (mode strict) |
| uv | gère l'environnement, les dépendances et le build |

## La CI (GitHub Actions)

La CI est un robot qui rejoue ces commandes sur GitHub à chaque push et à chaque pull request. Elle est définie dans `.github/workflows/ci.yml`.

Elle contient trois jobs :

1. **lint** : `ruff check`, `ruff format --check` et `pyright`.
2. **test** : `pytest`, sur Python 3.12 et 3.13.
3. **build** : `uv build`, lancé seulement si `lint` et `test` réussissent. Le résultat est publié en artefact `dist`.

Chaque job démarre sur une machine vide : il récupère le code, installe les dépendances avec `uv sync --locked`, puis lance ses commandes. L'option `--locked` fait échouer la CI si `uv.lock` n'est pas à jour avec `pyproject.toml`.

Une pull request peut être fusionnée quand les checks sont verts. Pour voir la cause d'un échec, ouvrez l'onglet **Checks** de la PR, puis le job rouge. Reproduisez ensuite la commande en échec en local.

## Branche de cours : blocs 5 à 11, refactoring du catalogue et de la tarification

Cette branche accompagne les blocs 5 à 11 du cours (cohésion, dépendances, injection, abstractions, découplage, testabilité, catégories de tests).
Elle part de `feat/prix-sqlite` et garde les `str` et les `Decimal`. Les commits suivent le cours :

| Commit | Bloc | Ce qu'il fait |
|--------|------|---------------|
| 1 | 5 à 10 | extrait `CalculateurDePrix`, crée le port `Catalogue`, deux adaptateurs, la racine de composition ; tests avec doublures, tests sociaux, test de contrat ; ajoute `mutmut` |
| 2 | 11 | ajoute les tests de `Book` et `Library` (PR #18), `match="999"`, le test d'arrondi sur une égalité |
| 3 | 7 | ajoute les racines de composition avec conteneur (`dependency-injector`, `punq`, `wireup`) |

| Fichier | Ce qu'il montre | Bloc |
|---------|-----------------|------|
| `src/bookai/tarif.py` | `CalculateurDePrix` et `total_avec_remise`, extraits de `LibraryMember` | 5 |
| `src/bookai/catalogue.py` | le port `Catalogue` (`Protocol`) et `LivreInconnuError` | 8 |
| `src/bookai/catalogue_sqlite.py` | l'adaptateur SQLite : le seul module qui importe `sqlite3` | 7, 8 |
| `src/bookai/catalogue_memoire.py` | le fake en mémoire | 10 |
| `src/bookai/composition.py` | la racine de composition écrite à la main | 7 |
| `src/bookai/conteneurs/` | la même racine avec `dependency-injector`, `punq`, puis les durées de vie avec `wireup` | 7 |
| `tests/test_tarif.py` | bouchon, espion, mock, tests sociaux | 10, 11 |
| `tests/test_catalogue_contrat.py` | le test de contrat sur le fake et sur SQLite, et le catalogue qui triche (`xfail` strict) | 8, 10 |
| `tests/test_composition.py` | le test d'assemblage (intégration) | 11 |
| `tests/test_conteneurs.py` | les racines avec conteneur donnent le même calcul | 7 |

Lire le diff : `git diff feat/prix-sqlite...cours/blocs-5-11-refactoring-catalogue-tarification`.

### Test de mutation

`uv run mutmut run` donne, sur `src/bookai/` hors `conteneurs/` :

| État | Mutants | Tués | Survivants | Sans test |
|------|--------:|-----:|-----------:|----------:|
| commit 1 | 106 | 70 | 22 | 14 |
| commit 2 | 106 | 93 | 13 | 0 |

Les tests des conteneurs sont exclus de la mesure : l'autowiring lit les signatures des constructeurs, que `mutmut` remplace par des enveloppes.

## Branche de cours : bloc 8, Repository

Cette branche prolonge `cours/blocs-5-11-refactoring-catalogue-tarification`. Elle accompagne la section « Repository » du bloc 8,
le test de contrat du bloc 10 et la tranche VSA du bloc 12.
Lire le diff : `git diff cours/blocs-5-11-refactoring-catalogue-tarification...cours/bloc-8-repository-livres`.

| Fichier | Ce qu'il montre | Bloc |
|---------|-----------------|------|
| `src/bookai/resultat.py` | `Ok`, `Err` et `Resultat` (même définition que la branche du bloc 4) | 3 |
| `src/bookai/livre_repository.py` | le port `LivreRepository` (`Protocol`) : chaque opération rend un `Resultat`, aucune exception ne sort ; `ajouter` et `mettre_a_jour` rendent le livre enregistré ; erreurs `LivreDejaPresent`, `LivreAbsent`, `PersistanceIndisponible` | 8 |
| `src/bookai/livre_repository_sqlite.py` | l'adaptateur : schéma, SQL, correspondance ligne ↔ `Book`, traduction de `sqlite3.Error` en `Err` ; `creer_schema` rend aussi un `Resultat` | 8 |
| `src/bookai/livre_repository_memoire.py` | le fake : un dictionnaire de copies | 10 |
| `src/bookai/emprunter_un_livre.py` | le cas d'usage qui reçoit le repository par son constructeur | 7, 8 |
| `src/bookai/composition.py` | `creer_emprunt` : la racine choisit l'adaptateur et crée le schéma au démarrage | 7 |
| `src/bookai/vsa/emprunter/handler.py` | la même fonctionnalité en tranche VSA, sans repository | 12 |
| `tests/test_livre_repository_contrat.py` | le test de contrat sur le fake et sur SQLite, dont le test qui détecte un fake partageant ses instances | 10 |
| `tests/test_vsa_emprunter.py` | la tranche testée sur une vraie base SQLite en mémoire | 12 |
