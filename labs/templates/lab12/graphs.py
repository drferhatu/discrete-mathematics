"""
Lab 12 · Graphs from Scratch
Discrete Mathematics (YMT211) · Fall 2026

Week 13 in code. Fill in every function marked TODO, one at a time, top to bottom.
Check yourself with:  python check.py

In this lab a graph is an ADJACENCY LIST: a dictionary from each vertex to the SET of its neighbours.

    {"Ada": {"Bora", "Cem"}, "Bora": {"Ada"}, "Cem": {"Ada"}, "Firat": set()}

All graphs here are simple and undirected: if "Bora" is in graph["Ada"], then "Ada" is in graph["Bora"].

Rules
- Do not change function names or parameters: the autograder calls them by name.
- Use only plain Python: no imports are needed (and no networkx).
"""


# ---------------------------------------------------------------------------
# Part A · Build a graph and look at degrees
# ---------------------------------------------------------------------------

def build_graph(vertices, edges) -> dict:
    """
    Build the adjacency list of an undirected graph.
    vertices: a list of names.   edges: a list of pairs (u, v).

    build_graph(["A", "B", "C"], [("A", "B")])  →  {"A": {"B"}, "B": {"A"}, "C": set()}

    1. Give every vertex an empty set:  graph = {v: set() for v in vertices}
    2. For every edge (u, v): add v to graph[u] AND add u to graph[v].
    A vertex without edges (like "C") still gets its empty set.
    """
    # TODO
    raise NotImplementedError


def degrees(graph) -> dict:
    """
    The degree of every vertex: a dictionary from vertex to its number of neighbours.

    degrees({"A": {"B", "C"}, "B": {"A"}, "C": {"A"}, "D": set()})  →  {"A": 2, "B": 1, "C": 1, "D": 0}
    """
    # TODO
    raise NotImplementedError


def edge_count(graph) -> int:
    """
    The number of edges, by the HANDSHAKE THEOREM: the sum of all degrees is twice the number
    of edges, so add up the degrees and halve.

    edge_count({"A": {"B", "C"}, "B": {"A"}, "C": {"A"}, "D": set()})  →  2
    """
    # TODO
    raise NotImplementedError


def odd_vertices(graph) -> list:
    """
    The vertices whose degree is odd, as a SORTED list. (There is always an even number of them.)

    odd_vertices({"A": {"B", "C"}, "B": {"A"}, "C": {"A"}, "D": set()})  →  ["B", "C"]
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Part B · Other ways to write the same graph
# ---------------------------------------------------------------------------

def edge_list(graph) -> list:
    """
    The edges as a SORTED list of pairs. Each edge appears ONCE, with the smaller vertex first.

    edge_list({"A": {"B", "C"}, "B": {"A"}, "C": {"A"}})  →  [("A", "B"), ("A", "C")]

    For every vertex u and every neighbour v of u: keep the pair (u, v) only if u < v.
    Then sort the list.
    """
    # TODO
    raise NotImplementedError


def to_matrix(graph, order) -> list:
    """
    The adjacency matrix as a list of rows. `order` is the list of vertices that names the rows
    and columns. The entry in row i, column j is 1 if order[i] and order[j] are neighbours, else 0.

    to_matrix({"A": {"B"}, "B": {"A"}, "C": set()}, ["A", "B", "C"])
        →  [[0, 1, 0],
            [1, 0, 0],
            [0, 0, 0]]

    One row:  [1 if v in graph[u] else 0 for v in order]      Make one such row for every u in order.
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Part C · Famous shapes
# ---------------------------------------------------------------------------

def complete_graph(n) -> dict:
    """
    K_n: the vertices are the numbers 0, 1, …, n − 1 and EVERY two different vertices are neighbours.

    complete_graph(3)  →  {0: {1, 2}, 1: {0, 2}, 2: {0, 1}}
    complete_graph(1)  →  {0: set()}

    The neighbours of u are all the numbers in range(n) except u itself.
    """
    # TODO
    raise NotImplementedError


def cycle_graph(n) -> dict:
    """
    C_n (n >= 3): the vertices 0, 1, …, n − 1 in a ring. Vertex i is joined to the next one,
    and the last vertex is joined back to 0.

    cycle_graph(4)  →  {0: {1, 3}, 1: {0, 2}, 2: {1, 3}, 3: {0, 2}}

    The two neighbours of i are (i + 1) % n and (i - 1) % n.   (% n makes the ring close.)
    """
    # TODO
    raise NotImplementedError


def is_valid_split(graph, left) -> bool:
    """
    BIPARTITE CHECK. `left` is a set of vertices; all other vertices form the right side.
    Return True if EVERY edge goes between the two sides: no edge joins two left vertices,
    and no edge joins two right vertices.

    square = {0: {1, 3}, 1: {0, 2}, 2: {1, 3}, 3: {0, 2}}
    is_valid_split(square, {0, 2})  →  True
    is_valid_split(square, {0, 1})  →  False      (0 and 1 are neighbours and both on the left)

    For every vertex u and every neighbour v: if (u in left) == (v in left), they are on the
    same side, so return False. If no edge fails, return True.
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Part D · Two real uses
# ---------------------------------------------------------------------------

def same_invariants(g, h) -> bool:
    """
    A quick test before asking "are g and h the same graph with other names?" (isomorphic).
    Return True if g and h have
      - the same number of vertices,
      - the same number of edges, and
      - the same degree sequence (the degrees, sorted).
    False means: certainly NOT isomorphic. True means only: they might be.

    same_invariants(cycle_graph(4), {"a": {"b", "c"}, "b": {"a", "d"}, "c": {"a", "d"}, "d": {"b", "c"}})  →  True
    same_invariants(cycle_graph(4), complete_graph(4))                                                →  False
    """
    # TODO
    raise NotImplementedError


def suggest_friends(graph, person) -> list:
    """
    "PEOPLE YOU MAY KNOW". Suggest the friends of person's friends: everyone who is not person,
    is not already a friend of person, and has at least one MUTUAL friend with person.
    Return their names, the person with the most mutual friends first; ties in alphabetical order.

    net = build_graph(["Ada", "Bora", "Cem", "Derya", "Ece"],
                      [("Ada", "Bora"), ("Ada", "Cem"), ("Bora", "Derya"), ("Cem", "Derya"), ("Cem", "Ece")])
    suggest_friends(net, "Ada")  →  ["Derya", "Ece"]       (Derya: 2 mutual friends, Ece: 1)

    The mutual friends of person and x are  graph[person] & graph[x]   (set intersection, week 8).
    Collect every candidate x with at least one mutual friend, then sort:
        sorted(candidates, key=lambda x: (-len(graph[person] & graph[x]), x))
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Try it:  python graphs.py
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    people = ["Ada", "Bora", "Cem", "Derya", "Ece", "Firat"]
    links = [("Ada", "Bora"), ("Ada", "Cem"), ("Bora", "Cem"), ("Cem", "Derya"), ("Derya", "Ece")]
    net = build_graph(people, links)
    print("adjacency list :")
    for person, friends in net.items():
        print(f"   {person:6}", sorted(friends))
    print("degrees        :", degrees(net))
    print("edges          :", edge_count(net))
    print("odd vertices   :", odd_vertices(net))
    print("edge list      :", edge_list(net))
    print("matrix         :")
    for row in to_matrix(net, people):
        print("   ", row)
    print("K5 has edges   :", edge_count(complete_graph(5)))
    print("C6, even/odd   :", is_valid_split(cycle_graph(6), {0, 2, 4}))
    print("C6 vs K4?      :", same_invariants(cycle_graph(6), complete_graph(4)))
    print("Ada may know   :", suggest_friends(net, "Ada"))
    print("Ece may know   :", suggest_friends(net, "Ece"))
