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

## Branche de cours : blocs 2 et 3, exceptions et types de résultat

Cette branche accompagne les blocs 2 et 3 du cours (smells, exceptions, `Maybe` et `Either`).
Elle part de `feat/prix-sqlite` et ajoute des modules autonomes, sans toucher au code existant.
Lire le diff : `git diff feat/prix-sqlite...cours/blocs-2-3-exceptions-et-resultat`.

| Fichier | Ce qu'il montre | Bloc |
|---------|-----------------|------|
| `src/bookai/prix.py` | une exception pour un cas d'erreur (`LivreInconnuError`), une valeur de retour `Trouve` ou `Inconnu` pour un cas attendu, `CalculateurDePrix` | 2, 3 |
| `src/bookai/avant.py` | `prix_de_la_saisie` avec des exceptions : la signature ne dit pas ce qui peut échouer | 3 |
| `src/bookai/panier.py` | le même calcul avec `Resultat` : `lire_isbn`, `ErreurPanier`, `total_du_panier`, `code_erreur` | 3 |
| `src/bookai/resultat.py` | `Ok`, `Err`, `Resultat` | 3 |
| `tests/test_prix.py`, `tests/test_panier.py` | le comportement de chacune des deux formes | 2, 3 |
