"""Tests for Lab 9 (sequences.py). Run them with:  python check.py"""
import random
import time

import sequences as s


def test_arithmetic():
    """arithmetic: start at a, add d, n terms"""
    assert s.arithmetic(2, 3, 5) == [2, 5, 8, 11, 14]
    assert s.arithmetic(10, -3, 4) == [10, 7, 4, 1]
    assert s.arithmetic(7, 2, 0) == [], "n = 0 gives an empty list"
    assert s.arithmetic(5, 0, 3) == [5, 5, 5]
    assert s.arithmetic(50, 20, 101)[100] == 2050


def test_geometric():
    """geometric: start at a, multiply by r, n terms"""
    assert s.geometric(1, 2, 6) == [1, 2, 4, 8, 16, 32]
    assert s.geometric(5, 3, 3) == [5, 15, 45]
    assert s.geometric(3, 1, 4) == [3, 3, 3, 3]
    assert s.geometric(2, -1, 4) == [2, -2, 2, -2]
    assert s.geometric(1, 2, 0) == [], "n = 0 gives an empty list"
    assert s.geometric(1, 2, 43)[42] == 4398046511104, "42 folds of paper"


def test_fib_small():
    """fib: F(0) = 0, F(1) = 1, then each term is the sum of the two before"""
    assert [s.fib(n) for n in range(12)] == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]


def test_fib_fast():
    """fib uses a loop, so fib(90) is instant (plain recursion would take centuries)"""
    t = time.perf_counter()
    assert s.fib(28) == 317811
    slow = time.perf_counter() - t > 0.01
    assert not slow, "fib is too slow: use a loop that remembers the last two numbers, not plain recursion"
    assert s.fib(90) == 2880067194370816120


def test_sigma():
    """sigma adds f(lo) + ... + f(hi), both ends included"""
    assert s.sigma(lambda i: i * i, 1, 4) == 30
    assert s.sigma(lambda i: 2 * i + 1, 0, 3) == 16
    assert s.sigma(lambda i: i, 5, 5) == 5, "lo = hi: exactly one term"
    assert s.sigma(lambda i: i, 3, 2) == 0, "lo > hi: nothing to add"
    assert s.sigma(lambda i: 2 ** i, 0, 10) == 2 ** 11 - 1


def test_gauss():
    """gauss uses the formula n(n + 1)/2, so it is instant even for a trillion"""
    assert s.gauss(100) == 5050
    assert s.gauss(0) == 0
    assert s.gauss(1) == 1
    for n in range(2, 60):
        assert s.gauss(n) == sum(range(1, n + 1))
    t = time.perf_counter()
    assert s.gauss(10 ** 12) == 500000000000500000000000
    assert time.perf_counter() - t < 1.0, "use the formula, not a loop"
    assert isinstance(s.gauss(7), int), "return an int: use // instead of /"


def test_diagonal():
    """diagonal flips rows[i][i], so the result differs from every row"""
    assert s.diagonal(["000", "110", "101"]) == "100"
    assert s.diagonal(["0"]) == "1"
    assert s.diagonal(["1111", "1111", "1111", "1111"]) == "0000"
    rng = random.Random(10)
    for n in range(1, 12):
        rows = ["".join(rng.choice("01") for _ in range(n)) for _ in range(n)]
        d = s.diagonal(rows)
        assert len(d) == n and set(d) <= {"0", "1"}
        assert all(d[i] != rows[i][i] for i in range(n))
        assert d not in rows, "the diagonal string can never be one of the rows"
