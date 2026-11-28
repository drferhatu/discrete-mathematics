"""
Lab 10 · Recursion and Closed Formulas
Discrete Mathematics (YMT211) · Fall 2026

Week 11 in code. Fill in every function marked TODO, one at a time, top to bottom.
Check yourself with:  python check.py

Rules
- Do not change function names or parameters: the autograder calls them by name.
- Use only plain Python: no imports are needed.
"""


# ---------------------------------------------------------------------------
# Part A · Recursion
# ---------------------------------------------------------------------------

def factorial(n) -> int:
    """
    n! for n >= 0, written RECURSIVELY: the function must call itself.
    Base case: 0! = 1.   Recursive step: n! = n * (n - 1)!

    factorial(0) → 1     factorial(4) → 24
    """
    # TODO
    raise NotImplementedError


def total_size(folder) -> int:
    """
    The total size of a folder. A folder is a dictionary: each value is either a number
    (the size of a file) or another dictionary (a sub-folder, to any depth).

    total_size({"a.py": 4, "b.md": 1})                          → 5
    total_size({"a.py": 4, "tests": {"t.py": 3, "data": {"big.csv": 120}}})  → 127
    total_size({})                                              → 0

    For each value: if it is a dictionary (isinstance(value, dict)), add total_size(value);
    otherwise add the number itself.
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Part B · From a step rule to a closed formula
#
# A recurrence is given as a start value a_0 and a function  step(prev, n)  that returns a_n
# from the previous term a_(n-1) and the position n:
#     a_n = a_(n-1) + 5         →  lambda prev, n: prev + 5
#     a_n = 2 * a_(n-1)         →  lambda prev, n: 2 * prev
#     a_n = a_(n-1) + n         →  lambda prev, n: prev + n
# ---------------------------------------------------------------------------

def unroll(start, step, n) -> list:
    """
    The terms a_0, a_1, ..., a_n of a recurrence, as a list of n + 1 numbers.

    unroll(3, lambda prev, n: prev + 5, 4)   → [3, 8, 13, 18, 23]
    unroll(0, lambda prev, n: prev + n, 4)   → [0, 1, 3, 6, 10]
    unroll(7, lambda prev, n: prev + 1, 0)   → [7]
    """
    # TODO
    raise NotImplementedError


def first_mismatch(start, step, closed, n):
    """
    Test a guessed closed formula against the recurrence for positions 0, 1, ..., n.
    Return the FIRST position k where closed(k) is not equal to a_k, or None if they all agree.

    first_mismatch(3, lambda prev, n: prev + 5, lambda n: 3 + 5 * n, 100)   → None
    first_mismatch(1, lambda prev, n: 2 * prev, lambda n: 2 * n, 100)       → 0   (2*0 = 0, but a_0 = 1)
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Part C · Tower of Hanoi
# ---------------------------------------------------------------------------

def hanoi(n, source="A", target="C", spare="B") -> list:
    """
    The moves that carry n disks from `source` to `target`, as a list of (from, to) pairs.

    hanoi(1) → [("A", "C")]
    hanoi(2) → [("A", "B"), ("A", "C"), ("B", "C")]
    hanoi(0) → []

    Recursive plan for n disks:
      1. move n - 1 disks from source to spare   (target is the free peg)
      2. move one disk from source to target
      3. move n - 1 disks from spare to target   (source is the free peg)
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Part D · Recurrences from real systems
# ---------------------------------------------------------------------------

def backoff(base, retries, cap) -> list:
    """
    Retry delays with exponential backoff: the first delay is `base`, every next delay is double
    the previous one, but no delay is ever larger than `cap`. Return a list of `retries` delays.

    backoff(1, 6, 60)     → [1, 2, 4, 8, 16, 32]
    backoff(1, 9, 60)     → [1, 2, 4, 8, 16, 32, 60, 60, 60]
    backoff(100, 4, 250)  → [100, 200, 250, 250]
    """
    # TODO
    raise NotImplementedError


def halvings(n) -> int:
    """
    How many times can you halve n (with integer division, n // 2) until you reach 1?
    Write it recursively:  halvings(1) = 0,  halvings(n) = 1 + halvings(n // 2).

    halvings(1) → 0     halvings(8) → 3     halvings(1024) → 10     halvings(1000) → 9
    """
    # TODO
    raise NotImplementedError


def first_bad(is_bad, n) -> int:
    """
    Your own git bisect. Versions are numbered 0, 1, ..., n - 1. Version 0 is good, version n - 1
    is bad, and once a version is bad, all later versions are bad too. is_bad(v) tests version v.
    Return the number of the FIRST bad version, calling is_bad as few times as possible:
    the tests allow at most halvings(n) + 1 calls, so testing the versions one by one is too slow.

    Keep two numbers: good (a version known to be good) and bad (a version known to be bad).
    While they are not neighbours, test the middle one and move good or bad to it.

    first_bad(lambda v: v >= 6, 10) → 6
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Try it:  python recursion.py
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("5!                 :", factorial(5))
    project = {"main.py": 4, "README.md": 1, "tests": {"test_main.py": 3, "data": {"big.csv": 120}}}
    print("size of project    :", total_size(project))
    print("log folder, 6 days :", unroll(3, lambda prev, n: prev + 5, 5))
    print("guess 3 + 5n       :", first_mismatch(3, lambda prev, n: prev + 5, lambda n: 3 + 5 * n, 1000))
    print("Hanoi, 3 disks     :", hanoi(3))
    print("moves for 1..8     :", [len(hanoi(n)) for n in range(1, 9)])
    print("retry delays       :", backoff(1, 9, 60))
    print("halvings(1024)     :", halvings(1024))
    print("first bad commit   :", first_bad(lambda v: v >= 700, 1024))
