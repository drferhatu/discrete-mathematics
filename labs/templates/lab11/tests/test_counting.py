"""Tests for Lab 11 (counting.py). Run them with:  python check.py"""
import inspect
import itertools
import math
import re

import counting as c


# Part A ---------------------------------------------------------------------

def test_count_configs():
    """count_configs multiplies the numbers of choices (product rule)"""
    assert c.count_configs({"os": ["linux", "mac", "windows"], "python": ["3.11", "3.12"]}) == 6
    assert c.count_configs({"size": ["S", "M", "L", "XL"]}) == 4
    assert c.count_configs({}) == 1, "no settings: exactly one (empty) configuration"
    assert c.count_configs({"a": [1, 2], "b": [], "c": [1, 2, 3]}) == 0, "a setting with no choices leaves no configuration"
    big = {f"s{i}": list(range(i + 2)) for i in range(8)}
    assert c.count_configs(big) == math.factorial(9)
    assert c.count_configs(big) == len(list(itertools.product(*big.values())))


def test_password_space():
    """password_space is alphabet_size ** length"""
    assert c.password_space(10, 4) == 10_000
    assert c.password_space(26, 2) == 676
    assert c.password_space(2, 32) == 4_294_967_296
    assert c.password_space(94, 12) == 94 ** 12, "the answer must be an exact whole number"
    assert c.password_space(26, 0) == 1, "there is exactly one password of length 0: the empty one"


def test_password_space_up_to():
    """password_space_up_to adds the cases, one for each length (sum rule)"""
    assert c.password_space_up_to(10, 1, 3) == 1110
    assert c.password_space_up_to(26, 2, 2) == 676, "min_length = max_length: only one length"
    assert c.password_space_up_to(10, 4, 6) == 1_110_000, "both ends are included"
    assert c.password_space_up_to(62, 8, 12) == sum(62 ** n for n in range(8, 13))


def test_with_at_least_one_digit():
    """with_at_least_one_digit counts the opposite: all − (no digit)"""
    assert c.with_at_least_one_digit(1) == 10
    assert c.with_at_least_one_digit(2) == 620
    assert c.with_at_least_one_digit(6) == 1_867_866_560
    # compare with a real count for short passwords
    symbols = "abcdefghijklmnopqrstuvwxyz0123456789"
    real = sum(1 for p in itertools.product(symbols, repeat=3) if any(ch.isdigit() for ch in p))
    assert c.with_at_least_one_digit(3) == real


# Part B ---------------------------------------------------------------------

def no_shortcuts():
    src = inspect.getsource(c)
    assert not re.search(r"\b(comb|perm|factorial)\b", src), "write the formulas yourself: no math.comb, math.perm or math.factorial"
    assert "itertools" not in src, "write the formulas yourself: no itertools"


def test_arrangements():
    """arrangements: P(n, k) = n · (n − 1) · … with k factors"""
    assert c.arrangements(8, 3) == 336
    assert c.arrangements(5, 5) == 120
    assert c.arrangements(5, 0) == 1, "an empty product is 1"
    assert c.arrangements(5, 1) == 5
    assert c.arrangements(3, 5) == 0, "5 different things out of 3: impossible"
    for n in range(0, 12):
        for k in range(0, 14):
            assert c.arrangements(n, k) == math.perm(n, k), f"P({n}, {k})"
    no_shortcuts()


def test_arrangements_match_a_real_list():
    """arrangements agrees with really listing every ordered choice"""
    for n in range(1, 7):
        for k in range(0, n + 1):
            assert c.arrangements(n, k) == len(list(itertools.permutations(range(n), k)))
    no_shortcuts()


def test_choose():
    """choose: C(n, k) = P(n, k) / k!"""
    assert c.choose(5, 2) == 10
    assert c.choose(4, 0) == 1
    assert c.choose(4, 4) == 1
    assert c.choose(3, 5) == 0
    assert c.choose(49, 6) == 13_983_816
    for n in range(0, 14):
        for k in range(0, 16):
            assert c.choose(n, k) == math.comb(n, k), f"C({n}, {k})"
    no_shortcuts()


def test_choose_is_exact():
    """choose returns an exact whole number, even when it is huge"""
    big = c.choose(100, 50)
    assert isinstance(big, int), "use // instead of / so the answer stays a whole number"
    assert big == math.comb(100, 50)
    assert c.choose(60, 30) == c.choose(60, 30) // 1 == math.comb(60, 30)
    no_shortcuts()


def test_pascal_row_small():
    """pascal_row: the first rows of the triangle"""
    assert c.pascal_row(0) == [1]
    assert c.pascal_row(1) == [1, 1]
    assert c.pascal_row(2) == [1, 2, 1]
    assert c.pascal_row(4) == [1, 4, 6, 4, 1]


def test_pascal_row_properties():
    """pascal_row(n) is C(n, 0) … C(n, n), and the row adds up to 2^n"""
    for n in range(0, 40):
        row = c.pascal_row(n)
        assert row == [math.comb(n, k) for k in range(n + 1)], f"row {n}"
        assert sum(row) == 2 ** n
    no_shortcuts()


# Part C ---------------------------------------------------------------------

def test_fullest_box():
    """fullest_box is items / boxes rounded up (generalized pigeonhole)"""
    assert c.fullest_box(13, 12) == 2
    assert c.fullest_box(12, 12) == 1
    assert c.fullest_box(1000, 6) == 167
    assert c.fullest_box(0, 5) == 0
    assert c.fullest_box(1, 5) == 1
    for items in range(0, 200):
        for boxes in range(1, 15):
            got = c.fullest_box(items, boxes)
            assert isinstance(got, int), "return a whole number"
            assert (got - 1) * boxes < items <= got * boxes or (items == 0 and got == 0), f"{items} items, {boxes} boxes"
    assert c.fullest_box(10 ** 30 + 1, 10 ** 15) == 10 ** 15 + 1, "use whole-number arithmetic: floats are not exact for big numbers"


def test_find_collision():
    """find_collision returns the first pair of items that share a box"""
    assert c.find_collision(["ada", "bob", "cleo", "dan"], len) == ("ada", "bob")
    assert c.find_collision(["a", "bb", "ccc"], len) is None
    assert c.find_collision([], len) is None
    assert c.find_collision([10, 21, 32, 43, 50], lambda x: x % 10) == (10, 50)
    assert c.find_collision([5, 16, 27, 8, 36], lambda x: x % 10) == (16, 36), "pair the later item with the FIRST item in its box, and stop at the first collision"
    assert c.find_collision([1, 12, 22, 31], lambda x: x % 10) == (12, 22), "return the collision you meet first when reading left to right"


def test_find_collision_pigeonhole():
    """find_collision: more items than boxes always gives a collision, and it calls bucket once per item"""
    calls = []

    def weak_hash(word):
        calls.append(word)
        return sum(ord(ch) for ch in word) % 7

    words = ["git", "push", "pull", "merge", "rebase", "log", "diff", "stash"]   # 8 words, 7 boxes
    pair = c.find_collision(words, weak_hash)
    assert pair is not None, "8 items in 7 boxes must collide"
    a, b = pair
    assert a != b and sum(map(ord, a)) % 7 == sum(map(ord, b)) % 7
    assert words.index(a) < words.index(b), "the pair is (earlier_item, later_item)"
    assert len(calls) <= len(words), "one call to bucket per item is enough: remember the boxes in a dictionary"


# Part D ---------------------------------------------------------------------

def test_all_different():
    """all_different: the probability that k birthdays are all different"""
    assert c.all_different(0) == 1.0
    assert c.all_different(1) == 1.0
    assert math.isclose(c.all_different(2), 364 / 365)
    assert math.isclose(c.all_different(23), 0.4927027656760144, rel_tol=1e-9)
    assert math.isclose(c.all_different(50), 0.029626420422011596, rel_tol=1e-9)
    assert c.all_different(366) == 0.0, "366 people, 365 days: pigeonhole says a match is certain"
    assert math.isclose(c.all_different(3, 10), 0.72), "days is a parameter: 10/10 · 9/10 · 8/10"


def test_people_needed():
    """people_needed: the smallest group in which a shared birthday is at least 50% likely"""
    assert c.people_needed() == 23
    assert c.people_needed(365) == 23
    assert c.people_needed(1) == 2
    assert c.people_needed(2) == 2, "2 days, 2 people: they match with probability exactly 0.5"
    assert c.people_needed(10) == 5
    assert c.people_needed(65536) == 302
