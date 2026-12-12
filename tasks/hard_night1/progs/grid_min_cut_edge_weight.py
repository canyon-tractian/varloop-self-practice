SPEC = '''
grid_min_cut_edge_weight(n, edges)

Given an undirected weighted graph with n nodes labeled 0 through n-1, return the minimum total weight of an edge cut whose removal separates node 0 from node 1.

Arguments:
- n: integer, 2 <= n <= 150.
- edges: list of triples (u, v, w), where 0 <= u < v <= n-1, u != v, and w is a nonnegative integer weight, 0 <= w <= 10^9. There are no duplicate edges and no self-loops. The graph may be disconnected.

Return value:
- A nonnegative integer: the minimum sum of weights of edges whose removal disconnects node 0 from node 1. If node 0 and node 1 are already disconnected, return 0.

Rules:
- The graph is undirected; each edge can be cut at most once.
- The solution must handle the largest input sizes in about one second.
- Input size limits: 2 <= n <= 150, 0 <= len(edges) <= 2000, 0 <= w <= 10^9.

Worked example:
grid_min_cut_edge_weight(3, [(0, 2, 4), (2, 1, 4)]) == 4
'''

ENTRY = "grid_min_cut_edge_weight"

def brute(n, edges):
    best = None
    for mask in range(1, 1 << n):
        if not (mask & 1):
            continue
        if mask & 2:
            continue
        total = 0
        for u, v, w in edges:
            if ((mask >> u) & 1) != ((mask >> v) & 1):
                total += w
        if best is None or total < best:
            best = total
    if best is None:
        return 0
    return best

def gen_small(rng):
    tuples = [
        (2, []),
        (2, [(0, 1, 0)]),
        (2, [(0, 1, 1)]),
        (2, [(0, 1, 10**9)]),
        (3, []),
        (3, [(0, 1, 7)]),
        (3, [(0, 2, 4), (2, 1, 4)]),
        (3, [(0, 1, 10), (0, 2, 2), (2, 1, 2)]),
        (4, [(0, 1, 5), (0, 2, 5), (1, 2, 5)]),
        (4, [(0, 2, 0), (2, 1, 0), (0, 1, 100)]),
        (4, [(0, 2, 5), (2, 1, 5), (0, 3, 5), (3, 1, 5)]),
        (5, [(0, 2, 1), (2, 1, 1), (0, 3, 2), (3, 1, 2), (2, 3, 100)]),
        (6, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1), (0, 5, 1)]),
        (4, [(0, 1, 3), (0, 2, 3), (0, 3, 3), (1, 2, 3), (1, 3, 3), (2, 3, 3)]),
    ]
    while len(tuples) < 30:
        n = rng.randint(2, 6)
        possible = [(u, v) for u in range(n) for v in range(u + 1, n)]
        rng.shuffle(possible)
        m = rng.randint(0, min(len(possible), 6))
        edges = [(u, v, rng.randint(0, 5)) for u, v in possible[:m]]
        tuples.append((n, edges))
    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 150
        target = 2000
        endpoints = set()
        weights = {}
        for i in range(n - 1):
            endpoints.add((i, i + 1))
            weights[(i, i + 1)] = rng.randint(1, 10**9)
        while len(endpoints) < target:
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u == v:
                continue
            if u > v:
                u, v = v, u
            if (u, v) in endpoints:
                continue
            endpoints.add((u, v))
            weights[(u, v)] = rng.randint(1, 10**9)
        edges = [(u, v, weights[(u, v)]) for u, v in endpoints]
        out.append((n, edges))
    return out
