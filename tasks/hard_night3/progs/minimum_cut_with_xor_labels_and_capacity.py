import random

SPEC = '''
minimum_cut_with_xor_labels_and_capacity(n, edges, s, t)

You are given a tree on n vertices labeled 0 through n-1. The edges list contains n-1 undirected edges as tuples (u, v, label, capacity). The vertices s and t are distinct. Every label is an integer from 0 to 15 inclusive. Every capacity is a nonnegative integer.

Choose a subset S of vertices such that s is in S and t is not in S. The cost of S is:

    xor of the labels of edges with exactly one endpoint in S
    + sum of the capacities of those same edges

Return the minimum possible cost over all valid subsets S.

Input limits: 2 <= n <= 2000, labels in [0, 15], capacities in [0, 10^9]. The solution must handle the largest inputs in about one second.

Worked example:
    n = 3
    edges = [(0, 1, 1, 5), (1, 2, 2, 7)]
    s = 0
    t = 2
    returns 6
'''

ENTRY = "minimum_cut_with_xor_labels_and_capacity"

def brute(n, edges, s, t):
    others = [v for v in range(n) if v != s and v != t]
    best = None
    for mask in range(1 << len(others)):
        side = {s}
        for idx, v in enumerate(others):
            if (mask >> idx) & 1:
                side.add(v)
        xor_labels = 0
        capacity_sum = 0
        for u, v, label, capacity in edges:
            if (u in side) != (v in side):
                xor_labels ^= label
                capacity_sum += capacity
        cost = xor_labels + capacity_sum
        if best is None or cost < best:
            best = cost
    return best

def gen_small(rng):
    cases = [
        (2, [(0, 1, 0, 0)], 0, 1),
        (2, [(0, 1, 15, 10 ** 9)], 0, 1),
        (3, [(0, 1, 1, 5), (1, 2, 2, 7)], 0, 2),
        (3, [(0, 1, 15, 0), (1, 2, 15, 0)], 0, 2),
        (3, [(0, 1, 7, 3), (1, 2, 7, 3)], 0, 2),
        (4, [(1, 0, 1, 10), (1, 2, 2, 20), (1, 3, 4, 30)], 0, 2),
        (4, [(0, 1, 1, 1), (1, 2, 2, 2), (2, 3, 4, 4)], 0, 3),
        (4, [(0, 1, 15, 0), (1, 2, 15, 0), (2, 3, 15, 0)], 0, 3),
        (5, [(0, 1, 0, 5), (1, 2, 0, 5), (2, 3, 0, 5), (3, 4, 0, 5)], 0, 4),
        (6, [(0, 1, 1, 1), (1, 2, 1, 1), (2, 3, 1, 1), (3, 4, 1, 1), (4, 5, 1, 1)], 0, 5),
        (7, [(0, 1, 1, 1), (1, 2, 2, 1), (2, 3, 3, 1), (3, 4, 4, 1), (4, 5, 5, 1), (5, 6, 6, 1)], 0, 6),
        (8, [(0, 1, 5, 100), (1, 2, 6, 100), (2, 3, 7, 100), (3, 4, 8, 100), (4, 5, 9, 100), (5, 6, 10, 100), (6, 7, 11, 100)], 0, 1),
        (9, [(0, 1, 1, 1), (1, 2, 2, 1), (2, 3, 4, 1), (3, 4, 8, 1), (4, 5, 1, 1), (5, 6, 2, 1), (6, 7, 4, 1), (7, 8, 8, 1)], 0, 8),
        (10, [(i, i + 1, 0, 0) for i in range(9)], 0, 9),
        (11, [(0, 1, 15, 10 ** 9)] + [(i, i + 1, 0, 0) for i in range(1, 10)], 0, 10),
    ]
    while len(cases) < 30:
        n = rng.randint(2, 9)
        edges = []
        for i in range(1, n):
            j = rng.randint(0, i - 1)
            edges.append((j, i, rng.randint(0, 15), rng.randint(0, 20)))
        s = 0
        t = rng.randint(1, n - 1)
        cases.append((n, edges, s, t))
    return cases

def gen_large(rng):
    n = 2000
    path_edges = [(i, i + 1, i % 16, (i % 7) + 1) for i in range(n - 1)]
    path_case = (n, path_edges, 0, n - 1)

    random_edges = []
    for i in range(1, n):
        j = rng.randint(0, i - 1)
        random_edges.append((j, i, rng.randint(0, 15), rng.randint(0, 10 ** 9)))
    random_case = (n, random_edges, 0, n - 1)

    star_edges = [(0, i, rng.randint(0, 15), rng.randint(0, 10 ** 9)) for i in range(1, n)]
    star_case = (n, star_edges, 0, 1)

    return [path_case, random_case, star_case]
