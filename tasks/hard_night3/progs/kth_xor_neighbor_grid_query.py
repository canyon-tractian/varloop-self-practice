import random

SPEC = '''
kth_xor_neighbor_grid_query(points, queries, k)

You are given a set of distinct integer grid positions `points` and a list of query integer grid positions `queries`. For two integer grid positions `a` and `b`, the xor distance is `a ^ b`.

For each query `q` in `queries`, find the `k`th smallest xor distance among all `p in points`, where `1 <= k <= len(points)`. Return the corresponding point `p` (as an integer) for that query. Because `p = q ^ distance`, each xor distance corresponds to at most one point, so no tie-breaking rule is needed.

Return a list of integers, one per query, in the same order as `queries`.

Input size limits:
- `points`: distinct integers, length up to 250000.
- `queries`: length up to 1500.
- `k`: integer between 1 and `len(points)`.
- All integer grid positions are between 0 and 2**20 - 1 inclusive.
- The solution must handle the largest sizes in about a second.

Worked example:
`points = [1, 2, 3, 4]`, `queries = [0, 5]`, `k = 2`
- For `q = 0`, distances are `[1, 2, 3, 4]`; the 2nd smallest distance is `2`, so `p = 0 ^ 2 = 2`.
- For `q = 5`, distances are `[4, 7, 6, 1]`; sorted distances are `[1, 4, 6, 7]`; the 2nd smallest distance is `4`, so `p = 5 ^ 4 = 1`.
Return `[2, 1]`.
'''

ENTRY = "kth_xor_neighbor_grid_query"

def brute(points, queries, k):
    answers = []
    for q in queries:
        distances = [p ^ q for p in points]
        distances.sort()
        d = distances[k - 1]
        answers.append(q ^ d)
    return answers

def gen_small(rng):
    tuples = [
        ([0], [0], 1),
        ([0], [5], 1),
        ([7], [7], 1),
        ([1, 2, 3, 4], [0, 5], 2),
        ([1, 2, 3, 4], [0], 4),
        ([1, 2, 3, 4], [0], 1),
        ([0, 1048575], [1048575], 2),
        ([0, 1048575], [0], 2),
        ([5, 9, 13], [7], 2),
        ([5, 9, 13], [7], 3),
        ([5, 9, 13], [7], 1),
        ([0, 1, 2, 3], [3], 2),
        ([8, 12, 4], [10], 2),
        ([15, 0, 8], [15], 2),
        ([6, 3, 5], [7], 2),
    ]
    while len(tuples) < 25:
        n = rng.randint(1, 6)
        pts = rng.sample(range(0, 32), n)
        m = rng.randint(1, 3)
        qs = [rng.randint(0, 31) for _ in range(m)]
        k = rng.randint(1, n)
        tuples.append((pts, qs, k))
    return tuples

def gen_large(rng):
    tuples = []
    ks = [100, 1, 1000]
    for k in ks:
        pts = rng.sample(range(2 ** 20), 250000)
        qs = [rng.randrange(2 ** 20) for _ in range(1500)]
        tuples.append((pts, qs, k))
    return tuples
