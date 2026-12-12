import random

SPEC = '''bipartite_cut_matching_xor_guard(n_left, n_right, forbidden_parity, edges)

Build a directed graph with source s, sink t, left vertices L = {0, ..., n_left - 1}, and right vertices R = {0, ..., n_right - 1}. Add s -> i for each i in L with capacity 10^18, j -> t for each j in R with capacity 10^18, and for each edge (u, v, cap, parity) add u -> v with capacity cap and parity parity. Source and sink edges are always allowed. A cut assignment chooses side(s) = 0, side(t) = 1, and a binary side for every left and right vertex. An edge crosses when its tail and head are on different sides. A cut is valid iff no crossing original edge has parity == forbidden_parity. The cut value is the sum of the capacities of all crossing edges, including source and sink edges. Return the minimum cut value over all valid assignments; return -1 if no valid assignment exists.

Input limits: 0 <= n_left, n_right <= 80; 0 <= len(edges) <= 3000; 0 <= cap <= 10^9; parity and forbidden_parity are in {0, 1}; 0 <= u < n_left and 0 <= v < n_right. Duplicate edges are allowed. The largest inputs must be handled in about a second.

Worked example: bipartite_cut_matching_xor_guard(1, 1, 1, [(0, 0, 5, 0)]) returns 5.'''

ENTRY = "bipartite_cut_matching_xor_guard"

INF = 10 ** 18

def brute(n_left, n_right, forbidden_parity, edges):
    best = None
    for x_bits in range(1 << n_left):
        x = [(x_bits >> i) & 1 for i in range(n_left)]
        for y_bits in range(1 << n_right):
            y = [(y_bits >> j) & 1 for j in range(n_right)]
            value = 0
            valid = True
            for i in range(n_left):
                if x[i] == 1:
                    value += INF
            for j in range(n_right):
                if y[j] == 0:
                    value += INF
            for u, v, cap, parity in edges:
                if x[u] != y[v]:
                    if parity == forbidden_parity:
                        valid = False
                        break
                    value += cap
            if valid:
                if best is None or value < best:
                    best = value
    return -1 if best is None else best

def gen_small(rng):
    tuples = [
        (0, 0, 0, []),
        (0, 0, 1, []),
        (1, 0, 0, []),
        (0, 1, 0, []),
        (1, 1, 1, [(0, 0, 5, 0)]),
        (1, 1, 0, [(0, 0, 5, 1)]),
        (1, 1, 1, [(0, 0, 0, 0)]),
        (2, 2, 1, [(0, 0, 1, 0), (1, 1, 2, 1)]),
        (2, 2, 0, [(0, 0, 3, 0), (1, 1, 4, 1)]),
        (2, 2, 1, [(0, 0, 7, 1), (1, 1, 8, 0)]),
        (3, 1, 0, [(0, 0, 2, 1), (1, 0, 3, 1), (2, 0, 4, 0)]),
        (1, 3, 1, [(0, 0, 2, 0), (0, 1, 3, 0), (0, 2, 4, 1)]),
        (2, 2, 0, [(0, 0, 10, 0), (0, 1, 20, 1), (1, 0, 30, 1), (1, 1, 40, 0)]),
        (2, 2, 1, [(0, 0, 10, 1), (0, 1, 20, 0), (1, 0, 30, 0), (1, 1, 40, 1)]),
        (3, 3, 0, [(i, j, (i + j + 1) * 7, (i + j) % 2) for i in range(3) for j in range(3)]),
        (3, 3, 1, [(i, j, (i * j + 1) * 3, (i * j) % 2) for i in range(3) for j in range(3)]),
        (4, 4, 0, [(0, 0, 1, 0)]),
        (4, 4, 1, [(0, 0, 1, 1)]),
        (2, 2, 0, [(0, 0, 5, 1), (0, 1, 5, 1), (1, 0, 5, 1), (1, 1, 5, 1)]),
        (2, 2, 1, [(0, 0, 5, 0), (0, 1, 5, 0), (1, 0, 5, 0), (1, 1, 5, 0)]),
    ]
    while len(tuples) < 25:
        n_left = rng.randint(0, 3)
        n_right = rng.randint(0, 3)
        forbidden = rng.randint(0, 1)
        edges = []
        for _ in range(rng.randint(0, 5)):
            if n_left and n_right:
                u = rng.randrange(n_left)
                v = rng.randrange(n_right)
                cap = rng.choice([0, 1, 5, 10, 100])
                parity = rng.randint(0, 1)
                edges.append((u, v, cap, parity))
        tuples.append((n_left, n_right, forbidden, edges))
    return tuples

def gen_large(rng):
    tuples = []
    for forbidden in (0, 1, 0):
        edges = []
        for _ in range(2500):
            u = rng.randrange(80)
            v = rng.randrange(80)
            cap = rng.randint(1, 100)
            parity = rng.randint(0, 1)
            edges.append((u, v, cap, parity))
        tuples.append((80, 80, forbidden, edges))
    return tuples
