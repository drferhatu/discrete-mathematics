"""
Lab 9 · Sequences: a taster
Discrete Mathematics (YMT211) · Fall 2026

Week 10 in code: six tiny functions. Fill in every function marked TODO, top to bottom.
Check yourself with:  python check.py

Rules
- Do not change function names or parameters: the autograder calls them by name.
- Use only plain Python: no imports are needed.
"""


def arithmetic(a, d, n) -> list:
    """
    The first n terms of the arithmetic sequence that starts at a and adds d every time.

    arithmetic(2, 3, 5)   → [2, 5, 8, 11, 14]
    arithmetic(10, -3, 4) → [10, 7, 4, 1]
    arithmetic(7, 2, 0)   → []
    """
    # TODO
    raise NotImplementedError


def geometric(a, r, n) -> list:
    """
    The first n terms of the geometric sequence that starts at a and multiplies by r every time.

    geometric(1, 2, 6)  → [1, 2, 4, 8, 16, 32]
    geometric(5, 3, 3)  → [5, 15, 45]
    """
    # TODO
    raise NotImplementedError


def fib(n) -> int:
    """
    The Fibonacci number F(n), where F(0) = 0, F(1) = 1 and F(n) = F(n-1) + F(n-2).
    Use a loop that remembers the last two numbers. (Plain recursion is far too slow for n = 90.)

    fib(0) → 0     fib(1) → 1     fib(6) → 8     fib(10) → 55
    """
    # TODO
    raise NotImplementedError


def sigma(f, lo, hi):
    """
    Sigma notation as a function: f(lo) + f(lo + 1) + ... + f(hi). Both ends are included.
    If lo > hi there is nothing to add: return 0.

    sigma(lambda i: i * i, 1, 4)     → 30      (1 + 4 + 9 + 16)
    sigma(lambda i: 2 * i + 1, 0, 3) → 16      (1 + 3 + 5 + 7)
    """
    # TODO
    raise NotImplementedError


def gauss(n) -> int:
    """
    1 + 2 + ... + n, computed with Gauss's formula n(n + 1)/2 and NOT with a loop:
    the tests call it with n = 1,000,000,000,000. Return an int (use // for the division).

    gauss(100) → 5050     gauss(0) → 0
    """
    # TODO
    raise NotImplementedError


def diagonal(rows) -> str:
    """
    Cantor's trick. rows is a list of n strings of "0" and "1", each of length n.
    Return the string of length n whose character i is the OPPOSITE of rows[i][i].
    The result differs from every row, so it cannot be in the list.

    diagonal(["000", "110", "101"]) → "100"
    diagonal(["0"])                 → "1"
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Try it:  python sequences.py
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("arithmetic :", arithmetic(2, 3, 8))
    print("geometric  :", geometric(1, 2, 11))
    print("Fibonacci  :", [fib(n) for n in range(15)])
    print("sum of i²  :", sigma(lambda i: i * i, 1, 10))
    print("1 + … + 100:", gauss(100))
    rows = ["0101", "1100", "0011", "1010"]
    print("diagonal   :", diagonal(rows), "is not in", rows)
