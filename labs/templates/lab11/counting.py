"""
Lab 11 · Counting, Pigeonholes and Birthdays
Discrete Mathematics (YMT211) · Fall 2026

Week 12 in code. Fill in every function marked TODO, one at a time, top to bottom.
Check yourself with:  python check.py

Rules
- Do not change function names or parameters: the autograder calls them by name.
- Use only plain Python: no imports are needed. Write the counting formulas yourself.
"""


# ---------------------------------------------------------------------------
# Part A · The basic rules
# ---------------------------------------------------------------------------

def count_configs(options) -> int:
    """
    PRODUCT RULE. options is a dictionary: each key is a setting, each value is the list of
    choices for that setting. Return how many different configurations there are:
    multiply the numbers of choices.

    count_configs({"os": ["linux", "mac", "windows"], "python": ["3.11", "3.12"]})  → 6
    count_configs({})                                                              → 1

    Start with total = 1 and multiply by len(choices) for every list of choices.
    """
    # TODO
    raise NotImplementedError


def password_space(alphabet_size, length) -> int:
    """
    How many different passwords of exactly this length are there, if every character is one
    of alphabet_size symbols? Product rule with the same number every time: k^n.

    password_space(10, 4) → 10000        (4-digit PINs)
    password_space(26, 2) → 676
    """
    # TODO
    raise NotImplementedError


def password_space_up_to(alphabet_size, min_length, max_length) -> int:
    """
    SUM RULE. How many passwords have a length from min_length to max_length (both included)?
    A password has exactly one length, so the cases do not overlap: add them.

    password_space_up_to(10, 1, 3) → 1110      (10 + 100 + 1000)
    password_space_up_to(26, 2, 2) → 676
    """
    # TODO
    raise NotImplementedError


def with_at_least_one_digit(length) -> int:
    """
    COUNT THE OPPOSITE. Characters are lowercase letters (26) or digits (10): 36 symbols.
    How many passwords of this length contain AT LEAST ONE digit?

        all passwords  −  passwords with no digit at all

    with_at_least_one_digit(1) → 10
    with_at_least_one_digit(2) → 620       (36² − 26² = 1296 − 676)
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Part B · Order or no order
# ---------------------------------------------------------------------------

def arrangements(n, k) -> int:
    """
    P(n, k): the number of ways to pick k of n different things when ORDER MATTERS
    and nothing is used twice:   n · (n − 1) · (n − 2) · …   (k factors).

    arrangements(8, 3) → 336       (gold, silver, bronze among 8 runners: 8 · 7 · 6)
    arrangements(5, 5) → 120       (5!)
    arrangements(5, 0) → 1         (an empty product is 1)
    arrangements(3, 5) → 0         (you cannot pick 5 different things out of 3)

    Start with result = 1 and multiply by n, n − 1, …: for i in range(k): result *= n - i
    """
    # TODO
    raise NotImplementedError


def choose(n, k) -> int:
    """
    C(n, k), "n choose k": the number of ways to pick k of n different things when ORDER DOES
    NOT MATTER. Every group of k things was counted k! times by arrangements(n, k), so

        C(n, k) = P(n, k) / k!           and k! is arrangements(k, k).

    choose(5, 2) → 10      choose(49, 6) → 13983816      choose(4, 0) → 1      choose(3, 5) → 0

    Use // (whole-number division), not /, so that big answers stay exact.
    """
    # TODO
    raise NotImplementedError


def pascal_row(n) -> list:
    """
    Row n of Pascal's triangle: [C(n, 0), C(n, 1), …, C(n, n)].
    Build it with the triangle's own rule, NOT with choose: start with row = [1]; to get the
    next row, put 1 at both ends and, in between, add each pair of neighbours.

    pascal_row(0) → [1]
    pascal_row(1) → [1, 1]
    pascal_row(4) → [1, 4, 6, 4, 1]

    One step:  row = [1] + [row[i] + row[i + 1] for i in range(len(row) - 1)] + [1]
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Part C · The pigeonhole principle
# ---------------------------------------------------------------------------

def fullest_box(items, boxes) -> int:
    """
    GENERALIZED PIGEONHOLE. items things go into boxes boxes (boxes >= 1), in any way at all.
    Return the number that SOME box is guaranteed to reach: items / boxes, rounded UP.

    fullest_box(13, 12) → 2       (13 people, 12 months)
    fullest_box(1000, 6) → 167    (1000 requests, 6 servers)
    fullest_box(12, 12) → 1       fullest_box(0, 5) → 0

    Use whole numbers only: (items + boxes - 1) // boxes rounds up without any float.
    """
    # TODO
    raise NotImplementedError


def find_collision(items, bucket):
    """
    items is a list of different things; bucket(item) says which box an item goes into
    (think of a hash function). Go through the items in order and return the FIRST collision
    you meet, as a pair (earlier_item, later_item) that share a box. Return None if every
    item gets its own box.

    find_collision(["ada", "bob", "cleo", "dan"], len)   → ("ada", "bob")     (both have length 3)
    find_collision(["a", "bb", "ccc"], len)              → None

    Keep a dictionary  seen = {}  from box to the first item that went there.
    For each item: b = bucket(item). If b is in seen, return (seen[b], item). Otherwise seen[b] = item.
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Part D · The birthday paradox
# ---------------------------------------------------------------------------

def all_different(k, days=365) -> float:
    """
    The probability that k people ALL have different birthdays, when a year has `days` days:

        (days / days) · ((days − 1) / days) · ((days − 2) / days) · …      (k factors)

    all_different(1)  → 1.0
    all_different(2)  → 0.99726…     (364 / 365)
    all_different(23) → 0.49270…
    all_different(366) → 0.0         (pigeonhole: a match is certain)

    Start with p = 1.0 and multiply: for i in range(k): p *= (days - i) / days
    """
    # TODO
    raise NotImplementedError


def people_needed(days=365) -> int:
    """
    The smallest number of people k for which a shared birthday is at least as likely as not:
    the first k with   1 − all_different(k, days) >= 0.5.

    people_needed()      → 23
    people_needed(65536) → 302      (a 16-bit hash: 302 files are enough for a likely collision)

    Start with k = 1 and add 1 while 1 - all_different(k, days) < 0.5.
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Try it:  python counting.py
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import random

    ci = {"os": ["linux", "mac", "windows"], "python": ["3.10", "3.11", "3.12", "3.13"], "db": ["sqlite", "postgres"]}
    print("CI jobs                  :", count_configs(ci))
    print("4-digit PINs             :", password_space(10, 4))
    print("8 lowercase letters      :", password_space(26, 8))
    print("PINs with 4 to 6 digits  :", password_space_up_to(10, 4, 6))
    print("6 chars, at least 1 digit:", with_at_least_one_digit(6))
    print("podiums, 8 runners       :", arrangements(8, 3))
    print("2 reviewers out of 5     :", choose(5, 2))
    print("Pascal, row 6            :", pascal_row(6))
    print("1000 requests, 6 servers :", fullest_box(1000, 6))
    words = ["git", "push", "pull", "merge", "rebase", "log", "diff"]
    print("first collision by length:", find_collision(words, len))
    print("23 people, all different :", round(all_different(23), 4))
    print("people needed (365 days) :", people_needed())

    # a simulation: 10,000 rooms of 23 people; in how many do two people share a birthday?
    rooms, shared = 10_000, 0
    for _ in range(rooms):
        birthdays = [random.randrange(365) for _ in range(23)]
        if len(set(birthdays)) < 23:
            shared += 1
    print("simulation, 23 people    :", shared / rooms, "of the rooms had a shared birthday")
