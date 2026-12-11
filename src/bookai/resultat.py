from collections.abc import Callable
from dataclasses import dataclass
from typing import Never


@dataclass(frozen=True)
class Ok[T]:
    valeur: T

    def map[U](self, f: Callable[[T], U]) -> "Ok[U]":
        return Ok(f(self.valeur))

    def and_then[U, F](self, f: Callable[[T], "Resultat[U, F]"]) -> "Resultat[U, F]":
        return f(self.valeur)

    def filter[F](self, condition: Callable[[T], bool], erreur: F) -> "Ok[T] | Err[F]":
        return self if condition(self.valeur) else Err(erreur)


@dataclass(frozen=True)
class Err[E]:
    erreur: E

    def map(self, f: Callable[[Never], object]) -> "Err[E]":
        return self

    def and_then(self, f: Callable[[Never], object]) -> "Err[E]":
        return self

    def filter(self, condition: Callable[[Never], bool], erreur: object) -> "Err[E]":
        return self


type Resultat[T, E] = Ok[T] | Err[E]
