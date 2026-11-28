"""Tests for Lab 10 (recursion.py). Run them with:  python check.py"""
import math
import random

import recursion as r


# Part A ---------------------------------------------------------------------

def test_factorial():
    """factorial: 0! = 1 and n! = n * (n - 1)!"""
    assert r.factorial(0) == 1
    assert r.factorial(1) == 1
    assert r.factorial(4) == 24
    for n in range(2, 30):
        assert r.factorial(n) == math.factorial(n)


def test_factorial_is_recursive():
    """factorial calls itself (it is written recursively)"""
    calls = []
    original = r.factorial

    def spy(n):
        calls.append(n)
        return original(n)

    r.factorial = spy
    try:
        assert original(5) == 120
    finally:
        r.factorial = original
    assert calls, "factorial(5) never called factorial again: write it with a base case and a recursive step"


def test_total_size_flat():
    """total_size adds up the files of a folder without sub-folders"""
    assert r.total_size({"a.py": 4, "b.md": 1}) == 5
    assert r.total_size({}) == 0
    assert r.total_size({"only.txt": 9}) == 9


def test_total_size_nested():
    """total_size follows sub-folders to any depth"""
    assert r.total_size({"a.py": 4, "tests": {"t.py": 3, "data": {"big.csv": 120}}}) == 127
    assert r.total_size({"empty": {}, "x": {"y": {"z": {"deep.txt": 7}}}}) == 7
    rng = random.Random(11)

    def make(depth):
        folder, size = {}, 0
        for i in range(rng.randint(0, 4)):
            s = rng.randint(1, 50)
            folder[f"f{i}"] = s
            size += s
        if depth:
            for i in range(rng.randint(0, 3)):
                folder[f"d{i}"], s = make(depth - 1)
                size += s
        return folder, size

    for _ in range(30):
        folder, size = make(4)
        assert r.total_size(folder) == size


# Part B ---------------------------------------------------------------------

def test_unroll():
    """unroll lists a_0, ..., a_n and gives the step the right position"""
    assert r.unroll(3, lambda prev, n: prev + 5, 4) == [3, 8, 13, 18, 23]
    assert r.unroll(1, lambda prev, n: 2 * prev, 5) == [1, 2, 4, 8, 16, 32]
    assert r.unroll(0, lambda prev, n: prev + n, 4) == [0, 1, 3, 6, 10], "pass the position n to step: a_n = a_(n-1) + n"
    assert r.unroll(7, lambda prev, n: prev + 1, 0) == [7], "n = 0: only the start value"
    assert r.unroll(1, lambda prev, n: prev * n, 6) == [1, 1, 2, 6, 24, 120, 720]


def test_first_mismatch_correct_formulas():
    """first_mismatch is None when the closed formula is right"""
    assert r.first_mismatch(3, lambda prev, n: prev + 5, lambda n: 3 + 5 * n, 200) is None
    assert r.first_mismatch(1, lambda prev, n: 2 * prev, lambda n: 2 ** n, 60) is None
    assert r.first_mismatch(0, lambda prev, n: prev + n, lambda n: n * (n + 1) // 2, 300) is None
    assert r.first_mismatch(0, lambda prev, n: 2 * prev + 1, lambda n: 2 ** n - 1, 60) is None


def test_first_mismatch_wrong_formulas():
    """first_mismatch finds the first position where a wrong guess fails"""
    assert r.first_mismatch(1, lambda prev, n: 2 * prev, lambda n: 2 * n, 100) == 0
    assert r.first_mismatch(1, lambda prev, n: 2 * prev, lambda n: n + 1, 100) == 2, "1, 2 agree; 4 ≠ 3"
    assert r.first_mismatch(41, lambda prev, n: prev + 2 * n, lambda n: 41 if n < 40 else 0, 100) == 1
    # a guess that is right for a long time, like n² + n + 41 in week 7
    assert r.first_mismatch(0, lambda prev, n: prev + 1, lambda n: n if n < 77 else 0, 100) == 77
    assert r.first_mismatch(0, lambda prev, n: prev + 1, lambda n: n if n < 77 else 0, 76) is None, "only positions 0..n are tested"


# Part C ---------------------------------------------------------------------

def play(n, moves, source="A", target="C"):
    """Replay the moves and check the rules of the game. Returns the pegs at the end."""
    pegs = {"A": [], "B": [], "C": []}
    pegs[source] = list(range(n, 0, -1))
    for i, (a, b) in enumerate(moves):
        assert pegs[a], f"move {i}: peg {a} is empty"
        disk = pegs[a].pop()
        assert not pegs[b] or pegs[b][-1] > disk, f"move {i}: disk {disk} goes on a smaller disk"
        pegs[b].append(disk)
    return pegs


def test_hanoi_small():
    """hanoi: the moves for 0, 1 and 2 disks"""
    assert r.hanoi(0) == []
    assert r.hanoi(1) == [("A", "C")]
    assert r.hanoi(2) == [("A", "B"), ("A", "C"), ("B", "C")]


def test_hanoi_rules():
    """hanoi: every move is legal and the whole tower ends on the target peg"""
    for n in range(1, 11):
        pegs = play(n, r.hanoi(n))
        assert pegs["C"] == list(range(n, 0, -1)) and not pegs["A"] and not pegs["B"], f"{n} disks: the tower is not on C"
    pegs = play(4, r.hanoi(4, "B", "A", "C"), source="B", target="A")
    assert pegs["A"] == [4, 3, 2, 1], "hanoi must respect the source, target and spare arguments"


def test_hanoi_count():
    """hanoi uses exactly 2^n − 1 moves"""
    for n in range(0, 13):
        assert len(r.hanoi(n)) == 2 ** n - 1, f"{n} disks need {2 ** n - 1} moves"


# Part D ---------------------------------------------------------------------

def test_backoff():
    """backoff doubles the delay and never goes above the cap"""
    assert r.backoff(1, 6, 60) == [1, 2, 4, 8, 16, 32]
    assert r.backoff(1, 9, 60) == [1, 2, 4, 8, 16, 32, 60, 60, 60]
    assert r.backoff(100, 4, 250) == [100, 200, 250, 250]
    assert r.backoff(5, 0, 60) == []
    assert r.backoff(90, 2, 60) == [60, 60], "even the first delay respects the cap"


def test_halvings():
    """halvings counts how many times n can be halved before it reaches 1"""
    assert r.halvings(1) == 0
    assert r.halvings(2) == 1
    assert r.halvings(8) == 3
    assert r.halvings(1000) == 9
    for k in range(0, 40):
        assert r.halvings(2 ** k) == k
    for n in range(1, 3000):
        assert r.halvings(n) == n.bit_length() - 1


def test_first_bad_correct():
    """first_bad finds the first bad version"""
    assert r.first_bad(lambda v: v >= 6, 10) == 6
    assert r.first_bad(lambda v: v >= 1, 2) == 1
    for n in (2, 3, 7, 16, 100):
        for answer in range(1, n):
            assert r.first_bad(lambda v: v >= answer, n) == answer, f"n = {n}: the first bad version is {answer}"


def test_first_bad_fast():
    """first_bad halves the range: at most halvings(n) + 1 tests, even for a million versions"""
    rng = random.Random(4)
    for n in (16, 1000, 1024, 1_000_000):
        for _ in range(20):
            answer = rng.randint(1, n - 1)
            calls = []

            def is_bad(v):
                calls.append(v)
                assert len(calls) <= 200, "too many tests: halve the range instead of going one by one"
                return v >= answer

            assert r.first_bad(is_bad, n) == answer
            limit = (n.bit_length() - 1) + 1
            assert len(calls) <= limit, f"n = {n}: used {len(calls)} tests, at most {limit} are needed"
