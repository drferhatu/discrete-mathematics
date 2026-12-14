"""Tests for Lab 12 (graphs.py). Run them with:  python check.py"""
import random

import graphs as g

PEOPLE = ["Ada", "Bora", "Cem", "Derya", "Ece", "Firat"]
LINKS = [("Ada", "Bora"), ("Ada", "Cem"), ("Bora", "Cem"), ("Cem", "Derya"), ("Derya", "Ece")]
NET = {"Ada": {"Bora", "Cem"}, "Bora": {"Ada", "Cem"}, "Cem": {"Ada", "Bora", "Derya"},
       "Derya": {"Cem", "Ece"}, "Ece": {"Derya"}, "Firat": set()}


def net():
    return {v: set(ns) for v, ns in NET.items()}


def random_graph(rng, n, p):
    """A random simple graph on 0..n-1, built by the tests themselves."""
    graph = {v: set() for v in range(n)}
    edges = []
    for u in range(n):
        for v in range(u + 1, n):
            if rng.random() < p:
                graph[u].add(v)
                graph[v].add(u)
                edges.append((u, v))
    return graph, edges


# Part A ---------------------------------------------------------------------

def test_build_graph():
    """build_graph makes the adjacency list, in both directions"""
    assert g.build_graph(["A", "B", "C"], [("A", "B")]) == {"A": {"B"}, "B": {"A"}, "C": set()}, \
        "add v to graph[u] AND u to graph[v]; a vertex without edges keeps an empty set"
    assert g.build_graph(PEOPLE, LINKS) == NET
    assert g.build_graph([], []) == {}
    assert g.build_graph([1, 2, 3], []) == {1: set(), 2: set(), 3: set()}
    built = g.build_graph(["A", "B"], [("A", "B"), ("B", "A")])
    assert built == {"A": {"B"}, "B": {"A"}}, "the same edge written twice is still one edge: use sets"


def test_build_graph_random():
    """build_graph agrees with graphs built by the tests"""
    rng = random.Random(12)
    for _ in range(30):
        graph, edges = random_graph(rng, rng.randint(1, 12), 0.4)
        rng.shuffle(edges)
        flipped = [(v, u) if rng.random() < 0.5 else (u, v) for u, v in edges]
        assert g.build_graph(list(range(len(graph))), flipped) == graph


def test_degrees():
    """degrees gives every vertex its number of neighbours"""
    assert g.degrees({"A": {"B", "C"}, "B": {"A"}, "C": {"A"}, "D": set()}) == {"A": 2, "B": 1, "C": 1, "D": 0}
    assert g.degrees(net()) == {"Ada": 2, "Bora": 2, "Cem": 3, "Derya": 2, "Ece": 1, "Firat": 0}
    assert g.degrees({}) == {}


def test_edge_count():
    """edge_count is half the sum of the degrees (handshake theorem)"""
    assert g.edge_count({"A": {"B", "C"}, "B": {"A"}, "C": {"A"}, "D": set()}) == 2
    assert g.edge_count(net()) == 5
    assert g.edge_count({"x": set()}) == 0
    rng = random.Random(5)
    for _ in range(30):
        graph, edges = random_graph(rng, rng.randint(1, 14), 0.5)
        got = g.edge_count(graph)
        assert got == len(edges)
        assert isinstance(got, int), "use // so that the answer is a whole number"


def test_odd_vertices():
    """odd_vertices lists the vertices of odd degree, sorted"""
    assert g.odd_vertices({"A": {"B", "C"}, "B": {"A"}, "C": {"A"}, "D": set()}) == ["B", "C"]
    assert g.odd_vertices(net()) == ["Cem", "Ece"]
    assert g.odd_vertices({"z": {"a"}, "a": {"z"}}) == ["a", "z"], "the list must be sorted"
    assert g.odd_vertices({0: {1, 2}, 1: {0, 2}, 2: {0, 1}}) == []
    rng = random.Random(7)
    for _ in range(30):
        graph, _ = random_graph(rng, rng.randint(1, 14), 0.5)
        odd = g.odd_vertices(graph)
        assert odd == sorted(v for v in graph if len(graph[v]) % 2 == 1)
        assert len(odd) % 2 == 0


# Part B ---------------------------------------------------------------------

def test_edge_list():
    """edge_list has every edge once, smaller vertex first, sorted"""
    assert g.edge_list({"A": {"B", "C"}, "B": {"A"}, "C": {"A"}}) == [("A", "B"), ("A", "C")]
    assert g.edge_list(net()) == sorted(LINKS)
    assert g.edge_list({"A": set(), "B": set()}) == []
    rng = random.Random(3)
    for _ in range(30):
        graph, edges = random_graph(rng, rng.randint(1, 12), 0.5)
        assert g.edge_list(graph) == sorted(edges), "each edge once, as (smaller, larger)"


def test_to_matrix():
    """to_matrix builds the 0/1 adjacency matrix in the given order"""
    assert g.to_matrix({"A": {"B"}, "B": {"A"}, "C": set()}, ["A", "B", "C"]) == [[0, 1, 0], [1, 0, 0], [0, 0, 0]]
    assert g.to_matrix(net(), PEOPLE) == [
        [0, 1, 1, 0, 0, 0],
        [1, 0, 1, 0, 0, 0],
        [1, 1, 0, 1, 0, 0],
        [0, 0, 1, 0, 1, 0],
        [0, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 0, 0],
    ]
    assert g.to_matrix({"A": {"B"}, "B": {"A"}, "C": set()}, ["C", "B", "A"]) == [[0, 0, 0], [0, 0, 1], [0, 1, 0]], \
        "rows and columns follow `order`, not the order of the dictionary"


def test_to_matrix_properties():
    """to_matrix: symmetric, zeros on the diagonal, and row sums are the degrees"""
    rng = random.Random(9)
    for _ in range(20):
        graph, _ = random_graph(rng, rng.randint(1, 10), 0.5)
        order = list(graph)
        rng.shuffle(order)
        m = g.to_matrix(graph, order)
        n = len(order)
        assert len(m) == n and all(len(row) == n for row in m)
        for i in range(n):
            assert m[i][i] == 0
            assert sum(m[i]) == len(graph[order[i]]), "the sum of a row is the degree of that vertex"
            for j in range(n):
                assert m[i][j] == m[j][i]
                assert m[i][j] in (0, 1) and (m[i][j] == 1) == (order[j] in graph[order[i]])


# Part C ---------------------------------------------------------------------

def test_complete_graph():
    """complete_graph(n) joins every two different vertices: n(n − 1)/2 edges"""
    assert g.complete_graph(1) == {0: set()}
    assert g.complete_graph(3) == {0: {1, 2}, 1: {0, 2}, 2: {0, 1}}
    for n in range(1, 12):
        k = g.complete_graph(n)
        assert set(k) == set(range(n))
        assert all(k[u] == set(range(n)) - {u} for u in k), "every vertex is a neighbour of every other vertex, but not of itself"
        assert sum(len(ns) for ns in k.values()) // 2 == n * (n - 1) // 2


def test_cycle_graph():
    """cycle_graph(n) is a ring: n vertices, n edges, every degree 2"""
    assert g.cycle_graph(4) == {0: {1, 3}, 1: {0, 2}, 2: {1, 3}, 3: {0, 2}}
    assert g.cycle_graph(3) == {0: {1, 2}, 1: {0, 2}, 2: {0, 1}}
    for n in range(3, 15):
        c = g.cycle_graph(n)
        assert set(c) == set(range(n))
        for i in range(n):
            assert c[i] == {(i + 1) % n, (i - 1) % n}, f"C{n}: vertex {i} is joined to the one before and the one after; {n - 1} is joined back to 0"


def test_is_valid_split():
    """is_valid_split: every edge must go between the left side and the right side"""
    square = {0: {1, 3}, 1: {0, 2}, 2: {1, 3}, 3: {0, 2}}
    assert g.is_valid_split(square, {0, 2}) is True
    assert g.is_valid_split(square, {1, 3}) is True
    assert g.is_valid_split(square, {0, 1}) is False, "0 and 1 are neighbours on the same side"
    assert g.is_valid_split(square, set()) is False, "all four on the right: every edge joins two right vertices"
    assert g.is_valid_split({"a": set(), "b": set()}, {"a"}) is True, "no edges: nothing can go wrong"
    users_movies = {"ali": {"Dune", "Heat"}, "eda": {"Dune"}, "Dune": {"ali", "eda"}, "Heat": {"ali"}, "Up": set()}
    assert g.is_valid_split(users_movies, {"ali", "eda"}) is True
    assert g.is_valid_split(users_movies, {"ali", "eda", "Heat"}) is False


def test_is_valid_split_cycles():
    """is_valid_split: even cycles can be split, a triangle cannot"""
    ring6 = {i: {(i + 1) % 6, (i - 1) % 6} for i in range(6)}
    assert g.is_valid_split(ring6, {0, 2, 4}) is True
    assert g.is_valid_split(ring6, {0, 1, 2}) is False
    triangle = {0: {1, 2}, 1: {0, 2}, 2: {0, 1}}
    for left in [set(), {0}, {1}, {2}, {0, 1}, {0, 2}, {1, 2}, {0, 1, 2}]:
        assert g.is_valid_split(triangle, left) is False, "a triangle is not bipartite: no split works"


# Part D ---------------------------------------------------------------------

def test_same_invariants():
    """same_invariants compares vertices, edges and the degree sequence"""
    square = {0: {1, 3}, 1: {0, 2}, 2: {1, 3}, 3: {0, 2}}
    renamed = {"a": {"b", "c"}, "b": {"a", "d"}, "c": {"a", "d"}, "d": {"b", "c"}}
    k4 = {u: {v for v in range(4) if v != u} for u in range(4)}
    assert g.same_invariants(square, renamed) is True
    assert g.same_invariants(square, k4) is False, "4 edges against 6 edges"
    assert g.same_invariants(square, {0: {1}, 1: {0}}) is False, "4 vertices against 2 vertices"
    path = {0: {1}, 1: {0, 2}, 2: {1, 3}, 3: {2}}
    star = {0: {1, 2, 3}, 1: {0}, 2: {0}, 3: {0}}
    assert g.same_invariants(path, star) is False, "same vertices and edges, but degrees 1, 1, 2, 2 against 1, 1, 1, 3"
    other_path = {"a": {"b", "c"}, "b": {"a"}, "c": {"a", "d"}, "d": {"c"}}
    assert g.same_invariants(path, other_path) is True, "sort the degrees before comparing: 1, 2, 2, 1 and 2, 1, 2, 1 are the same sequence"
    lopsided = {0: {1, 2}, 1: {0}, 2: {0}, 3: set()}
    balanced = {0: {1}, 1: {0}, 2: {3}, 3: {2}}
    assert g.same_invariants(lopsided, balanced) is False, "sort the degrees before comparing: 0, 1, 1, 2 against 1, 1, 1, 1"
    ring6 = {i: {(i + 1) % 6, (i - 1) % 6} for i in range(6)}
    two_triangles = {0: {1, 2}, 1: {0, 2}, 2: {0, 1}, 3: {4, 5}, 4: {3, 5}, 5: {3, 4}}
    assert g.same_invariants(ring6, two_triangles) is True, "the three numbers agree (even though these two are not isomorphic)"


def test_suggest_friends():
    """suggest_friends: friends of friends, most mutual friends first"""
    small = {"Ada": {"Bora", "Cem"}, "Bora": {"Ada", "Derya"}, "Cem": {"Ada", "Derya", "Ece"},
             "Derya": {"Bora", "Cem"}, "Ece": {"Cem"}}
    assert g.suggest_friends(small, "Ada") == ["Derya", "Ece"]
    assert g.suggest_friends(net(), "Ada") == ["Derya"], "Bora and Cem are already friends; Ece and Firat share no friend with Ada"
    assert g.suggest_friends(net(), "Ece") == ["Cem"]
    assert g.suggest_friends(net(), "Firat") == []
    assert g.suggest_friends(net(), "Cem") == ["Ece"], "never suggest the person themselves or an existing friend"


def test_suggest_friends_ranking():
    """suggest_friends: ties are in alphabetical order"""
    hub = {"me": {"a", "b", "c"}, "a": {"me", "zed", "kim", "ali"}, "b": {"me", "zed", "kim"}, "c": {"me", "zed", "ali"},
           "zed": {"a", "b", "c"}, "kim": {"a", "b"}, "ali": {"a", "c"}, "far": {"zed"}}
    assert g.suggest_friends(hub, "me") == ["zed", "ali", "kim"], "zed has 3 mutual friends; ali and kim have 2 each, so alphabetical"
