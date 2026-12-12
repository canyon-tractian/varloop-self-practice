import itertools

SPEC = '''edge_weight_xor_min_cut_landscape(n, edges, source, sink)
You are given an undirected graph with n vertices numbered 0 through n - 1. Each edge is a triple (u, v, w), where 0 <= u, v < n, u != v, and w is a positive power of two. All edge weights are distinct. source and sink are distinct vertices. For a split (S, V \\\\ S) with source in S and sink not in S, the cut cost is the bitwise xor of the weights of edges whose endpoints lie on different sides. Return the minimum possible cut cost as an integer.
Rules: edges are undirected and are listed once; multiple edges between the same pair are allowed only if their weights are distinct powers of two; the answer is a nonnegative integer.
Input size limits: 2 <= n <= 150, 0 <= len(edges) <= 60, and all weights are distinct powers of two with exponents below 60, so the answer fits in a 64-bit integer. The solution must handle the largest inputs in about one second.
Worked example: edge_weight_xor_min_cut_landscape(3, [(0, 1, 1), (1, 2, 2), (0, 2, 4)], 0, 2) returns 5. The split S = {0} crosses edges (0, 1, 1) and (0, 2, 4), costing 1 ^ 4 = 5; the split S = {0, 1} crosses edges (0, 2, 4) and (1, 2, 2), costing 4 ^ 2 = 6.
'''

ENTRY = "edge_weight_xor_min_cut_landscape"

def brute(n, edges, source, sink):
    others = [i for i in range(n) if i != source and i != sink]
    best = None
    for r in range(len(others) + 1):
        for combo in itertools.combinations(others, r):
            side = set(combo)
            side.add(source)
            cost = 0
            for u, v, w in edges:
                if (u in side) != (v in side):
                    cost ^= w
            if best is None or cost < best:
                best = cost
    return best

def gen_small(rng):
    fixed = [
        (2, [], 0, 1),
        (2, [(0, 1, 1)], 0, 1),
        (2, [(0, 1, 2)], 0, 1),
        (2, [(0, 1, 4)], 0, 1),
        (3, [], 0, 2),
        (3, [(0, 1, 1)], 0, 2),
        (3, [(0, 1, 1), (1, 2, 2)], 0, 2),
        (3, [(0, 1, 1), (1, 2, 2), (0, 2, 4)], 0, 2),
        (3, [(0, 1, 1), (0, 2, 2), (1, 2, 4)], 0, 2),
        (3, [(0, 1, 2), (1, 2, 1)], 0, 2),
        (4, [], 0, 3),
        (4, [(0, 1, 1), (1, 2, 2), (2, 3, 4)], 0, 3),
        (4, [(0, 1, 1), (1, 2, 2), (2, 3, 4), (0, 3, 8)], 0, 3),
        (4, [(0, 1, 1), (0, 2, 2), (0, 3, 4), (1, 2, 8), (1, 3, 16), (2, 3, 32)], 0, 3),
        (4, [(0, 1, 1), (1, 2, 2), (2, 3, 4), (0, 2, 8)], 0, 3),
        (5, [(0, 1, 1), (1, 2, 2), (2, 3, 4), (3, 4, 8)], 0, 4),
        (5, [(0, 1, 1), (1, 2, 2), (2, 3, 4), (3, 4, 8), (0, 4, 16)], 0, 4),
        (5, [(0, 1, 1), (0, 2, 2), (0, 3, 4), (0, 4, 8)], 0, 4),
        (5, [(0, 1, 1), (1, 2, 2), (2, 3, 4), (3, 4, 8), (0, 4, 16), (1, 3, 32)], 0, 4),
        (5, [(0, 1, 1), (0, 2, 2), (1, 2, 4), (2, 3, 8), (3, 4, 16)], 0, 4),
        (6, [(0, 1, 1), (1, 2, 2), (2, 3, 4), (3, 4, 8), (4, 5, 16)], 0, 5),
        (6, [(0, 1, 1), (1, 2, 2), (2, 3, 4), (3, 4, 8), (4, 5, 16), (0, 5, 32)], 0, 5),
        (6, [(0, 1, 1), (0, 2, 2), (0, 3, 4), (0, 4, 8), (0, 5, 16)], 0, 5),
        (6, [(0, 1, 1), (1, 2, 2), (2, 3, 4), (3, 4, 8), (4, 5, 16), (0, 3, 32)], 0, 5),
        (6, [(0, 1, 1), (0, 2, 2), (0, 3, 4), (0, 4, 8), (0, 5, 16), (1, 2, 32)], 0, 5),
    ]
    out = list(fixed)
    for _ in range(12):
        n = rng.randint(2, 6)
        all_pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        max_m = min(6, len(all_pairs))
        m = rng.randint(0, max_m)
        pairs = rng.sample(all_pairs, m)
        exponents = list(range(m))
        rng.shuffle(exponents)
        weights = [1 << e for e in exponents]
        edges = [(i, j, w) for (i, j), w in zip(pairs, weights)]
        out.append((n, edges, 0, n - 1))
    return out

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 150
        m = 60
        all_pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        pairs = rng.sample(all_pairs, m)
        exponents = list(range(m))
        rng.shuffle(exponents)
        weights = [1 << e for e in exponents]
        edges = [(i, j, w) for (i, j), w in zip(pairs, weights)]
        source = rng.randrange(n)
        sink = rng.randrange(n)
        while sink == source:
            sink = rng.randrange(n)
        out.append((n, edges, source, sink))
    return out
