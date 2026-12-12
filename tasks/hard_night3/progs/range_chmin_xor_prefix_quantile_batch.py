SPEC = '''
range_chmin_xor_prefix_quantile_batch(n, A, updates, queries)

Apply all range chmin updates to A, then answer prefix xor/quantile queries.

Arguments:
- n: length of A.
- A: list of n integers.
- updates: list of (l, r, v), inclusive 0-based indices, meaning for every index j in [l, r], A[j] = min(A[j], v). Updates are applied in the given order.
- queries: list of (i, k), where 0 <= i < n and 1 <= k <= i + 1.

For each query (i, k), let P be the final array slice A[0:i+1]. Return a tuple (xor_prefix, kth_value), where:
- xor_prefix = P[0] ^ P[1] ^ ... ^ P[i]
- kth_value = the kth smallest element of P, using 1-based k.

Return a list of tuples in query order.

Limits:
- 0 <= n <= 10000
- 0 <= len(updates) <= 10000
- 0 <= len(queries) <= 10000
- 0 <= A[j] < 2^30
- 0 <= v < 2^30
- 1 <= k <= i + 1
- The solution must handle the largest allowed sizes in about a second.

Worked example:
range_chmin_xor_prefix_quantile_batch(4, [5, 1, 4, 1], [(0, 2, 2), (1, 3, 3)], [(3, 2), (1, 1)])
returns [(0, 1), (3, 1)]
'''

ENTRY = "range_chmin_xor_prefix_quantile_batch"


def brute(n, A, updates, queries):
    a = list(A)
    for l, r, v in updates:
        for j in range(l, r + 1):
            if a[j] > v:
                a[j] = v
    out = []
    for i, k in queries:
        p = a[:i + 1]
        xor_prefix = 0
        for x in p:
            xor_prefix ^= x
        kth_value = sorted(p)[k - 1]
        out.append((xor_prefix, kth_value))
    return out


def gen_small(rng):
    tuples = [
        (0, [], [], []),
        (1, [7], [], [(0, 1)]),
        (1, [9], [(0, 0, 4)], [(0, 1)]),
        (4, [5, 5, 5, 5], [], [(3, 1), (3, 4)]),
        (3, [0, 10 ** 9, 5], [(0, 2, 10 ** 9 + 1)], [(2, 1), (2, 3)]),
        (3, [9, 8, 7], [(0, 2, 5)], [(2, 1), (2, 3)]),
        (5, [1, 2, 3, 4, 5], [(1, 3, 10)], [(4, 2)]),
        (5, [1, 2, 3, 4, 5], [(1, 3, 2)], [(4, 2), (4, 5)]),
        (2, [3, 6], [(0, 1, 4)], [(1, 1), (1, 2)]),
        (6, [2, 4, 6, 8, 10, 12], [(0, 5, 1)], [(5, 6)]),
        (3, [8, 8, 8], [(0, 1, 9), (1, 2, 7)], [(2, 2)]),
        (2, [1, 2], [(0, 0, 100), (1, 1, 100)], [(1, 2)]),
    ]
    while len(tuples) < 25:
        n = rng.randint(1, 6)
        a = [rng.randint(0, 5) for _ in range(n)]
        updates = []
        for _ in range(rng.randint(0, 3)):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            v = rng.randint(0, 6)
            updates.append((l, r, v))
        queries = []
        for _ in range(rng.randint(0, 3)):
            i = rng.randint(0, n - 1)
            k = rng.randint(1, i + 1)
            queries.append((i, k))
        tuples.append((n, a, updates, queries))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 10000
        a = [rng.randint(0, (1 << 30) - 1) for _ in range(n)]
        updates = []
        for _ in range(10000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            v = rng.randint(0, (1 << 30) - 1)
            updates.append((l, r, v))
        queries = []
        for _ in range(10000):
            i = rng.randint(0, n - 1)
            k = rng.randint(1, i + 1)
            queries.append((i, k))
        tuples.append((n, a, updates, queries))
    return tuples
