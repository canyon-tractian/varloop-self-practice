import itertools
import random

SPEC = """
xor_weighted_forest_connectivity_cover(n, edges, target_parity)

You are given an undirected simple graph on n vertices labeled 0..n-1.
`edges` is a list of (u, v, w) tuples with 0 <= u < v < n, no duplicate
edges, and nonnegative integer xor labels w. `target_parity` is 0 or 1.

A connectivity cover is a spanning tree: it connects all n vertices and has
n-1 edges. Its parity cost is (n-1) mod 2. Its xor cost is the xor of the
edge labels in the tree.

Return the minimum xor cost over all spanning trees whose parity cost
equals `target_parity`. Return -1 if no spanning tree exists or if every
spanning tree has the wrong parity.

Limits: n <= 18, len(edges) <= 150, 0 <= w < 2^20, target_parity in {0,1}.
The largest inputs must be solved in about a second.

Worked example:
xor_weighted_forest_connectivity_cover(3, [(0,1,5),(1,2,6),(0,2,7)], 0)
returns 1, using edges (1,2,6) and (0,2,7): 6 xor 7 = 1.
"""

ENTRY = "xor_weighted_forest_connectivity_cover"


def brute(n, edges, target_parity):
    if n == 0:
        return 0
    if n == 1:
        return 0 if target_parity == 0 else -1

    def find(parent, x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(parent, a, b):
        ra, rb = find(parent, a), find(parent, b)
        if ra != rb:
            parent[rb] = ra

    best = None
    for combo in itertools.combinations(edges, n - 1):
        parent = list(range(n))
        xor_val = 0
        ok = True
        for u, v, w in combo:
            xor_val ^= w
            if find(parent, u) == find(parent, v):
                ok = False
                break
            union(parent, u, v)
        if not ok:
            continue
        if len({find(parent, i) for i in range(n)}) != 1:
            continue
        if (n - 1) % 2 != target_parity:
            continue
        if best is None or xor_val < best:
            best = xor_val
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        (1, [], 0),
        (1, [], 1),
        (2, [(0, 1, 5)], 1),
        (2, [(0, 1, 5)], 0),
        (3, [], 0),
        (3, [(0, 1, 0), (1, 2, 0)], 0),
        (3, [(0, 1, 3), (1, 2, 3), (0, 2, 3)], 0),
        (3, [(0, 1, 5), (1, 2, 6), (0, 2, 7)], 0),
        (3, [(0, 1, 5), (1, 2, 6), (0, 2, 7)], 1),
        (3, [(0, 1, (1 << 20) - 1), (1, 2, 0)], 0),
        (4, [(0, 1, 1), (1, 2, 2), (2, 3, 4), (0, 3, 8)], 1),
        (4, [(0, 1, 0), (1, 2, 0), (2, 3, 0), (0, 2, 0), (1, 3, 0)], 0),
        (5, [(0, 1, 9), (1, 2, 9), (2, 3, 9), (3, 4, 9)], 0),
        (5, [(0, 1, 9), (1, 2, 9), (2, 3, 9), (3, 4, 9)], 1),
        (6, [(0, 1, 1), (1, 2, 2), (2, 3, 4), (3, 4, 8), (4, 5, 16), (0, 5, 32)], 1),
    ]
    for _ in range(35):
        n = rng.randint(1, 6)
        all_edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        rng.shuffle(all_edges)
        m = rng.randint(0, min(len(all_edges), 12))
        edges = [(i, j, rng.randint(0, 15)) for i, j in all_edges[:m]]
        cases.append((n, edges, rng.randint(0, 1)))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 18
        m = 150
        edge_set = {(i, i + 1) for i in range(n - 1)}
        all_edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        rng.shuffle(all_edges)
        for edge in all_edges:
            if len(edge_set) >= m:
                break
            edge_set.add(edge)
        edges = [(i, j, rng.randint(0, (1 << 20) - 1)) for i, j in edge_set]
        cases.append((n, edges, rng.randint(0, 1)))
    return cases
