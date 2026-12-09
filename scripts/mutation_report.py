"""Produit le commentaire Markdown de la PR à partir des résultats de mutmut.

Usage (après `mutmut run` et `mutmut export-cicd-stats`) :
    uv run python scripts/mutation_report.py > mutation-report.md
"""

from __future__ import annotations

import json
import re
import subprocess
from collections import defaultdict
from pathlib import Path

MARKER = "<!-- mutation-report -->"
STATS = Path("mutants/mutmut-cicd-stats.json")
SURVIVOR_RE = re.compile(r"^\s*(\S+): survived\s*$")

# Explication pédagogique par fonction mutée. Les fonctions absentes reçoivent le texte générique.
HINTS: dict[str, str] = {
    "calculator": (
        "Le seul test de `calculator` vérifie qu'une `ZeroDivisionError` est levée. "
        "`total` vaut 0 au premier tour, donc `1 / total` plante avant que la formule "
        "soit évaluée. Changer `+` en `-`, `2` en `3` ou `1` en `2` ne modifie jamais ce "
        "comportement : le test passe quand même. Ce test fige un bogue au lieu de "
        "vérifier un résultat attendu."
    ),
}
GENERIC_HINT = (
    "Aucun test ne vérifie la valeur ou l'effet que ce changement modifie. "
    "Il faut une assertion qui échoue quand le code est altéré de cette façon."
)


def run(*args: str) -> str:
    return subprocess.run(args, check=True, capture_output=True, text=True).stdout


def survivors() -> list[str]:
    out = run("uv", "run", "mutmut", "results")
    return [m.group(1) for line in out.splitlines() if (m := SURVIVOR_RE.match(line))]


def function_name(mutant: str) -> str:
    """`bookai.library_member.xǁLibraryMemberǁcalculator__mutmut_4` devient `calculator`."""
    base = mutant.split(".")[-1].split("__mutmut_")[0]
    return base.split("ǁ")[-1].removeprefix("x_")


def diff_of(mutant: str) -> str:
    out = run("uv", "run", "mutmut", "show", mutant)
    lines = out.splitlines()
    start = next((i for i, line in enumerate(lines) if line.startswith("--- ")), 0)
    return "\n".join(lines[start:])


def build() -> str:
    stats = json.loads(STATS.read_text(encoding="utf-8"))
    total = stats["total"]
    killed = stats["killed"]
    survived = stats["survived"]
    score = round(100 * killed / total) if total else 100

    out = [
        MARKER,
        "## 🧬 Résultat du test de mutation",
        "",
        "Les tests de cette PR ont été écrits par une IA. Ils passent au vert. "
        "Le test de mutation mesure s'ils détectent vraiment une modification du code.",
        "",
        "| Mutants générés | 🎉 Tués | 🙁 Survivants | Score |",
        "| ---: | ---: | ---: | ---: |",
        f"| {total} | {killed} | {survived} | **{score} %** |",
        "",
        "### Comment lire ce résultat",
        "",
        "- Un **mutant** est une copie du code avec une petite modification : `+` devient `-`, "
        "`2` devient `3`, une condition est inversée.",
        "- Si au moins un test échoue, le mutant est **tué** 🎉 : les tests ont vu le changement.",
        "- Si tous les tests passent, le mutant **survit** 🙁 : le code a changé de "
        "comportement et aucun test ne l'a remarqué.",
        "- La couverture de lignes indique quelles lignes s'exécutent. Le score de mutation "
        "indique si les assertions vérifient ce qu'elles produisent. "
        "Une ligne couverte peut rester sans vérification.",
        "",
    ]

    names = survivors()
    if not names:
        out += ["Aucun mutant ne survit : chaque modification testée fait échouer un test.", ""]
        return "\n".join(out)

    by_function: dict[str, list[str]] = defaultdict(list)
    for name in names:
        by_function[function_name(name)].append(name)

    out += [f"### Les {survived} survivants", ""]
    for func, mutants in sorted(by_function.items()):
        hint = HINTS.get(func, GENERIC_HINT)
        out += [f"#### `{func}` : {len(mutants)} survivant(s)", "", hint, ""]
        for mutant in mutants:
            out += [
                f"<details><summary><code>{mutant.split('.')[-1]}</code></summary>",
                "",
                "```diff",
                diff_of(mutant),
                "```",
                "",
                "</details>",
                "",
            ]

    out += [
        "### À faire",
        "",
        "1. Choisir un survivant et lire son diff.",
        "2. Écrire le test qui échoue quand le code est altéré ainsi. "
        "Pour `calculator`, décider d'abord du résultat attendu, puis corriger le code.",
        "3. Relancer en local : `uv run mutmut run`, puis `uv run mutmut results`.",
        "",
        "Cette étape de la CI signale les survivants sans faire échouer la PR.",
        "",
    ]
    return "\n".join(out)


if __name__ == "__main__":
    print(build())
