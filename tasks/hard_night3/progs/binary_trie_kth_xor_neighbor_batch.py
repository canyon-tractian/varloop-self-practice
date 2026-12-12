import random

SPEC = '''
binary_trie_kth_xor_neighbor_batch(values, queries)

Build a binary trie over the 32-bit representations of the distinct nonnegative integers in `values`. Trie order is numeric order of those 32-bit representations. For each query `(key, k, budget)`, consider the stored integers `x` whose xor distance `popcount(x ^ key)` is at most `budget`. Return the `k`th such integer in trie order, 1-based; return `None` if fewer than `k` integers qualify. Return a list with one result per query, in query order.

Rules:
- `values` is a list of distinct integers, each `< 2**32`.
- `queries` is a list of `(key, k, budget)` where `key < 2**32`, `k >= 1`, and `0 <= budget <= 32`.
- xor distance is the number of set bits in `x ^ key`.
- Trie order is ascending numeric order of 32-bit representations.
- Return exactly a list of ints/None, one per query.

Limits: `len(values) <= 100000`, `len(queries) <= 5000`, all integers `< 2**32`, budget `<= 32`. The largest inputs must be handled in about a second.

Worked example:
values = [5, 6, 7, 9]
queries = [(5, 1, 1), (5, 2, 1), (6, 1, 0), (0, 1, 32), (5, 3, 1)]
returns = [5, 7, 6, 5, None]

Reason: for key 5 and budget 1, qualifying values are [5, 7]; for key 6 and budget 0, only 6 qualifies; for key 0 and budget 32, all values qualify; for key 5 and budget 1, only two values qualify, so k=3 returns None.
'''

ENTRY = "binary_trie_kth_xor_neighbor_batch"


def brute(values, queries):
    def popcount(x):
        return bin(x).count("1")

    out = []
    for key, k, budget in queries:
        qualifying = [x for x in values if popcount(x ^ key) <= budget]
        qualifying.sort()
        if k <= len(qualifying):
            out.append(qualifying[k - 1])
        else:
            out.append(None)
    return out


def gen_small(rng):
    cases = [
        ([], [(0, 1, 0)]),
        ([], []),
        ([0], [(0, 1, 0)]),
        ([0], [(0, 2, 32)]),
        ([7], [(7, 1, 0), (7, 1, 32)]),
        ([5, 6, 7, 9], [(5, 1, 1), (5, 2, 1), (6, 1, 0), (0, 1, 32), (5, 3, 1)]),
        ([1, 2, 3, 4, 5, 6, 7], [(3, 4, 32), (3, 8, 32)]),
        ([0, 1, 2, 3], [(0, 1, 0), (1, 1, 0), (2, 1, 0), (3, 1, 0)]),
        ([0, 15], [(15, 1, 4), (0, 2, 4)]),
        ([8, 9, 10, 11], [(8, 2, 1), (11, 1, 1)]),
        ([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
         [(7, 2, 1), (7, 3, 1), (7, 5, 2), (15, 16, 32)]),
        ([0, 1, 2, 3, 4, 5, 6, 7], [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1)]),
        ([3, 5, 6, 9, 10], [(5, 1, 0), (5, 2, 0), (5, 1, 1)]),
        ([0, 2, 4, 6, 8, 10, 12, 14], [(0, 1, 1), (0, 2, 1), (0, 3, 1)]),
        ([1, 3, 5, 7, 9, 11, 13, 15], [(15, 8, 0), (15, 7, 1), (15, 6, 2)]),
        ([0, 1, 4, 5, 8, 9], [(0, 1, 2), (0, 2, 2), (0, 3, 2), (0, 4, 2)]),
        ([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
         [(15, 1, 0), (15, 2, 0), (15, 1, 1), (15, 2, 1)]),
        ([0, 1, 2, 3, 4, 5, 6, 7], [(0, 1, 3), (0, 2, 3), (0, 8, 3)]),
        ([0, 1, 2, 3, 4, 5, 6, 7], [(7, 1, 3), (7, 2, 3), (7, 8, 3)]),
        ([0, 1, 2, 3, 4, 5, 6, 7], [(3, 1, 0), (3, 2, 0), (3, 1, 1)]),
    ]
    while len(cases) < 25:
        n = rng.randint(1, 8)
        values = list(rng.sample(range(16), n))
        q = []
        for _ in range(rng.randint(1, 4)):
            q.append((rng.randint(0, 15), rng.randint(1, 4), rng.randint(0, 4)))
        cases.append((values, q))
    return cases


def gen_large(rng):
    max_n = 100000
    max_q = 5000
    cases = []
    for _ in range(3):
        values = list(rng.sample(range(1 << 32), max_n))
        queries = []
        for _ in range(max_q):
            queries.append((
                rng.randint(0, (1 << 32) - 1),
                rng.randint(1, 3),
                rng.randint(0, 32),
            ))
        cases.append((values, queries))
    return cases
