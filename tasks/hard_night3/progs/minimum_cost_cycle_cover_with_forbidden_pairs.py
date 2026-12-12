import random

SPEC = '''minimum_cost_cycle_cover_with_forbidden_pairs(n, weights, forbidden, required)

Complete directed graph on vertices 0..n-1. weights[i][j] is the nonnegative integer cost of edge i -> j. forbidden is a list of [i, j] pairs that may not be used. required is a list of distinct vertices that must be covered by the cycle cover.

Find a minimum-cost cycle cover of exactly the required vertices: a permutation pi of required such that following i -> pi(i) for i in required decomposes into directed cycles, covers every required vertex exactly once, and uses no forbidden edge.

Return (total_cost, cycles), where cycles is a list of cycles. Each cycle is a list of vertices in cyclic order starting from the smallest vertex in that cycle and following the chosen edges. The cycles list is sorted by their first element. Among all minimum-cost covers, return the lexicographically smallest cycles list. If no such cover exists, return None.

Input limits: n is at most 240. weights has n rows and n columns. forbidden has at most 200 pairs. required has at most n vertices. A solution must handle the largest inputs in about one second.

Example: minimum_cost_cycle_cover_with_forbidden_pairs(2, [[9, 1], [2, 9]], [], [0, 1]) returns (3, [[0, 1]]).'''

ENTRY = "minimum_cost_cycle_cover_with_forbidden_pairs"

def brute(n, weights, forbidden, required):
    import itertools

    req = list(required)
    forbidden_set = {tuple(p) for p in forbidden}

    def cycles_from_perm(perm):
        seen = set()
        cycles = []
        for start in req:
            if start in seen:
                continue
            cyc = [start]
            seen.add(start)
            cur = perm[start]
            while cur != start:
                if cur in seen:
                    return None
                cyc.append(cur)
                seen.add(cur)
                cur = perm[cur]
            # normalize: rotate so smallest vertex first
            m = min(cyc)
            idx = cyc.index(m)
            cyc = cyc[idx:] + cyc[:idx]
            cycles.append(cyc)
        cycles.sort(key=lambda c: c[0])
        return cycles

    best = None
    for perm_values in itertools.permutations(req):
        perm = dict(zip(req, perm_values))
        if any((i, perm[i]) in forbidden_set for i in req):
            continue
        cyc = cycles_from_perm(perm)
        if cyc is None:
            continue
        cost = sum(weights[i][perm[i]] for i in req)
        cand = (cost, cyc)
        if best is None or cand < best:
            best = cand
    return best

def gen_small(rng):
    tuples = []

    def w(n, diag=0, off=5):
        return [[diag if i == j else off for j in range(n)] for i in range(n)]

    tuples.append((3, w(3, 0, 4), [], []))
    tuples.append((1, [[5]], [], [0]))
    tuples.append((1, [[5]], [[0, 0]], [0]))
    tuples.append((2, [[9, 1], [2, 9]], [], [0, 1]))
    tuples.append((2, [[1, 9], [9, 2]], [], [0, 1]))
    tuples.append((2, [[0, 5], [5, 0]], [], [0, 1]))
    tuples.append((3, [[1, 4, 2], [3, 1, 5], [6, 7, 1]], [], [0, 1, 2]))
    tuples.append((3, [[1, 4, 2], [3, 1, 5], [6, 7, 1]], [[0, 1], [1, 0]], [0, 1]))
    tuples.append((3, [[2, 0, 9], [9, 2, 0], [0, 9, 2]], [], [0, 1, 2]))
    tuples.append((4, [[0, 3, 8, 1], [2, 0, 4, 7], [5, 6, 0, 2], [1, 9, 3, 0]], [[0, 1]], [0, 1, 2, 3]))
    tuples.append((4, [[0, 1, 2, 3], [4, 0, 1, 2], [3, 4, 0, 1], [2, 3, 4, 0]], [[0, 1], [1, 2], [2, 3], [3, 0]], [0, 1, 2, 3]))
    tuples.append((5, [[0, 1, 2, 3, 4], [5, 0, 1, 2, 3], [4, 5, 0, 1, 2], [3, 4, 5, 0, 1], [2, 3, 4, 5, 0]], [], [0, 1, 2, 3, 4]))

    for _ in range(22):
        n = rng.randint(1, 5)
        weights = [[rng.randint(0, 9) for _ in range(n)] for _ in range(n)]
        forbidden = []
        for i in range(n):
            for j in range(n):
                if i != j and rng.random() < 0.15:
                    forbidden.append([i, j])
        required = list(range(n))
        rng.shuffle(required)
        if rng.random() < 0.25:
            required = required[:rng.randint(1, len(required))]
        tuples.append((n, weights, forbidden, required))

    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 240
        weights = [[0 if i == j else rng.randint(1, 99) for j in range(n)] for i in range(n)]
        forbidden = []
        seen = set()
        while len(forbidden) < 150:
            i = rng.randrange(n)
            j = rng.randrange(n)
            if i == j or (i, j) in seen:
                continue
            seen.add((i, j))
            forbidden.append([i, j])
        tuples.append((n, weights, forbidden, list(range(n))))
    return tuples
