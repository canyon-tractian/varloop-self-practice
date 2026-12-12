import itertools

SPEC = '''
least_weight_cycle_cover_comparability_graph(n, forbidden, weights, limit)

You are given a constrained directed graph on nodes 0, 1, ..., n-1. The forbidden list encodes forced-order constraints of a comparability graph: a pair [u, v] in forbidden may not be used as an added edge. weights is an n by n list of nonnegative integers, where weights[u][v] is the cost of adding edge u -> v. limit is a nonnegative integer maximum total added cost.

A cycle cover is a permutation pi of the nodes such that, for every i, the edge i -> pi(i) is allowed: pi(i) != i and [i, pi(i)] is not in forbidden. The n edges i -> pi(i) then form disjoint cycles covering every node.

Return the minimum possible sum_{i=0}^{n-1} weights[i][pi(i)] over all valid cycle covers whose total cost is at most limit. If no valid cycle cover exists with cost at most limit, return -1. For n = 0, return 0.

Input limits: 0 <= n <= 300; weights has length n and every row has length n; weights entries are integers from 0 to 10^9; forbidden contains at most 1000 distinct [u, v] pairs with 0 <= u, v < n and u != v; limit is an integer from 0 to 10^12. The solution must handle the largest allowed inputs, including n = 300, in about a second.

Worked example:
least_weight_cycle_cover_comparability_graph(
    3,
    [],
    [[5, 1, 9], [3, 4, 2], [6, 7, 8]],
    10
)
returns 9, using the cycle cover 0 -> 1 -> 2 -> 0 with cost 1 + 2 + 6 = 9. With limit 8, the same input returns -1.
'''

ENTRY = "least_weight_cycle_cover_comparability_graph"


def brute(n, forbidden, weights, limit):
    if n == 0:
        return 0
    forb = set((int(u), int(v)) for u, v in forbidden)
    best = None
    for perm in itertools.permutations(range(n)):
        total = 0
        ok = True
        for i, j in enumerate(perm):
            if j == i:
                ok = False
                break
            if (i, j) in forb:
                ok = False
                break
            total += weights[i][j]
        if not ok:
            continue
        if total > limit:
            continue
        if best is None or total < best:
            best = total
    return -1 if best is None else best


def gen_small(rng):
    tuples = [
        (0, [], [], 0),
        (1, [], [[5]], 10),
        (2, [], [[9, 1], [2, 8]], 10),
        (2, [[0, 1]], [[9, 1], [2, 8]], 10),
        (2, [], [[9, 1], [2, 8]], 2),
        (3, [], [[5, 1, 9], [3, 4, 2], [6, 7, 8]], 10),
        (3, [], [[5, 1, 9], [3, 4, 2], [6, 7, 8]], 8),
        (3, [[0, 1], [1, 2], [2, 0]], [[5, 1, 9], [3, 4, 2], [6, 7, 8]], 100),
        (4, [], [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]], 0),
        (5, [], [[10, 10, 10, 10, 10], [10, 10, 10, 10, 10], [10, 10, 10, 10, 10], [10, 10, 10, 10, 10], [10, 10, 10, 10, 10]], 49),
        (5, [], [[10, 10, 10, 10, 10], [10, 10, 10, 10, 10], [10, 10, 10, 10, 10], [10, 10, 10, 10, 10], [10, 10, 10, 10, 10]], 50),
        (4, [[0, 1], [1, 2], [2, 3], [3, 0]], [[1, 100, 100, 100], [100, 1, 100, 100], [100, 100, 1, 100], [100, 100, 100, 1]], 10),
        (4, [[0, 1], [1, 0], [2, 3], [3, 2]], [[0, 5, 0, 5], [5, 0, 5, 0], [0, 5, 0, 5], [5, 0, 5, 0]], 10),
        (3, [[0, 2], [1, 0], [2, 1]], [[1, 2, 100], [100, 1, 2], [2, 100, 1]], 10),
        (6, [], [[0, 1, 2, 3, 4, 5], [5, 0, 1, 2, 3, 4], [4, 5, 0, 1, 2, 3], [3, 4, 5, 0, 1, 2], [2, 3, 4, 5, 0, 1], [1, 2, 3, 4, 5, 0]], 15),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 5)
        weights = [[rng.randint(0, 20) for _ in range(n)] for _ in range(n)]
        forb = []
        for i in range(n):
            for j in range(n):
                if i != j and rng.random() < 0.15:
                    forb.append([i, j])
        limit = rng.randint(0, 100)
        tuples.append((n, forb, weights, limit))
    return tuples


def gen_large(rng):
    out = []
    for _ in range(3):
        n = 300
        weights = [[rng.randint(50, 1000) for _ in range(n)] for _ in range(n)]
        for i in range(n):
            weights[i][(i + 1) % n] = 1
        forb = []
        seen = set()
        while len(forb) < 120:
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u == v:
                continue
            if v == (u + 1) % n:
                continue
            if (u, v) in seen:
                continue
            seen.add((u, v))
            forb.append([u, v])
        limit = n + 5
        out.append((n, forb, weights, limit))
    return out
