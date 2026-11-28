"""
Lab 8 · Relations and Functions: practice
Discrete Mathematics (YMT211) · Fall 2026

Practice only: nothing to accept, nothing to push, no grade.
Fill in the functions marked TODO, then run:   python relations.py
The checks at the bottom print :) or :( for every exercise.

A relation is a Python set of pairs, for example  R = {(1, 2), (2, 1)}.
A function is a Python dictionary, for example    f = {"a": 1, "b": 2}.
"""


# --- Part 1 · Relations (week 9, capsules 3 to 7) ---------------------------

def is_reflexive(R, A) -> bool:
    """Every element a of the set A has its loop: (a, a) is in R."""
    # TODO
    raise NotImplementedError


def is_symmetric(R) -> bool:
    """Every arrow has a return arrow: if (a, b) is in R, then (b, a) is in R."""
    # TODO
    raise NotImplementedError


def is_antisymmetric(R) -> bool:
    """No two DIFFERENT elements point at each other."""
    # TODO
    raise NotImplementedError


def is_transitive(R) -> bool:
    """Every two-step path has its shortcut: (a, b) and (b, c) in R give (a, c) in R."""
    # TODO
    raise NotImplementedError


def equivalence_class(R, a) -> set:
    """The class of a: the set of all b with (a, b) in R."""
    # TODO
    raise NotImplementedError


# --- Part 2 · Functions (week 9, capsules 11 to 15) -------------------------

def is_one_to_one(f) -> bool:
    """Different inputs give different outputs: no value of the dictionary appears twice."""
    # TODO
    raise NotImplementedError


def is_onto(f, B) -> bool:
    """Every element of the codomain B is the output of some input."""
    # TODO
    raise NotImplementedError


def inverse(f) -> dict:
    """Turn every arrow around: if f sends a to b, the inverse sends b to a. (Assume f is a bijection.)"""
    # TODO
    raise NotImplementedError


# --- Checks: you do not need to change anything below -----------------------

def _check(name, test):
    try:
        ok = test()
    except NotImplementedError:
        ok, name = False, f"{name}  (not written yet)"
    except Exception as e:                      # a crash counts as "not yet"
        ok, name = False, f"{name}  ({type(e).__name__}: {e})"
    print((":) " if ok else ":( ") + name)
    return bool(ok)


if __name__ == "__main__":
    A = {1, 2, 3}
    LEQ = {(a, b) for a in A for b in A if a <= b}
    PARITY = {(a, b) for a in range(1, 7) for b in range(1, 7) if a % 2 == b % 2}
    f = {"a": 1, "b": 2, "c": 3}
    g = {"a": 1, "b": 1, "c": 3}
    results = [
        _check("is_reflexive", lambda: is_reflexive(LEQ, A) is True
               and is_reflexive({(1, 1), (2, 2)}, A) is False),
        _check("is_symmetric", lambda: is_symmetric({(1, 2), (2, 1)}) is True
               and is_symmetric({(1, 2), (2, 1), (2, 3)}) is False and is_symmetric(set()) is True),
        _check("is_antisymmetric", lambda: is_antisymmetric(LEQ) is True
               and is_antisymmetric({(1, 2), (2, 1)}) is False and is_antisymmetric({(1, 1), (2, 2)}) is True),
        _check("is_transitive", lambda: is_transitive(LEQ) is True
               and is_transitive({(1, 2), (2, 3)}) is False and is_transitive({(1, 2), (2, 3), (1, 3)}) is True),
        _check("equivalence_class", lambda: equivalence_class(PARITY, 1) == {1, 3, 5}
               and equivalence_class(PARITY, 4) == {2, 4, 6}),
        _check("is_one_to_one", lambda: is_one_to_one(f) is True and is_one_to_one(g) is False),
        _check("is_onto", lambda: is_onto(f, {1, 2, 3}) is True
               and is_onto(g, {1, 2, 3}) is False and is_onto(g, {1, 3}) is True),
        _check("inverse", lambda: inverse(f) == {1: "a", 2: "b", 3: "c"}),
    ]
    print(f"{sum(results)}/{len(results)} exercises done")
