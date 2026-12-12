import math

SPEC = '''
Given a static array a of n integers and m range quantile queries, answer all queries offline.

Each query is a tuple (l, r, q), where 0 <= l <= r < n are inclusive 0-based indices and q is an integer in [0, 100]. For the subarray a[l:r+1], sort it ascending into b. The q-quantile is b[max(1, ceil(q * len(b) / 100)) - 1], using 1-based nearest-rank indexing. Thus q = 0 returns the minimum and q = 100 returns the maximum.

Return a list containing one value per query, in query order.

Constraints: 1 <= n <= 20000, 0 <= m <= 20000, 0 <= l <= r < n, 0 <= q <= 100. All queries are valid. The solution must handle the largest allowed sizes in about a second.

Example:
a = [4, 1, 3, 2]
queries = [(0, 3, 0), (0, 3, 50), (0, 3, 100), (0, 1, 50)]
returns [1, 2, 4, 1]
'''

ENTRY = "monotone_queue_range_quantile_batch"


def brute(a, queries):
    out = []
    for l, r, q in queries:
        b = sorted(a[l:r + 1])
        idx = max(1, math.ceil(q * len(b) / 100))
        out.append(b[idx - 1])
    return out


def gen_small(rng):
    cases = [
        ([], []),
        ([7], [(0, 0, 0), (0, 0, 50), (0, 0, 100)]),
        ([5, 5, 5], [(0, 2, 0), (0, 2, 50), (0, 2, 100)]),
        ([3, 1, 2], [(0, 2, 25), (0, 2, 50), (0, 2, 75)]),
        ([10, 20, 30, 40], [(0, 3, 0), (0, 3, 25), (0, 3, 50), (0, 3, 75), (0, 3, 100)]),
        ([1, 2, 3, 4, 5], [(0, 4, 20), (0, 4, 40), (0, 4, 60), (0, 4, 80)]),
        ([9, 9, 1, 1], [(0, 3, 50), (0, 1, 100), (2, 3, 0)]),
        ([2, 2, 2, 2, 2, 2], [(0, 5, 50)]),
        ([8, 6, 4, 2], [(0, 3, 10), (0, 3, 90)]),
        ([1], [(0, 0, 50)]),
    ]
    for _ in range(18):
        n = rng.randint(1, 6)
        a = [rng.randint(-5, 5) for _ in range(n)]
        m = rng.randint(0, 4)
        queries = []
        for _ in range(m):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            q = rng.choice([0, 10, 25, 50, 75, 90, 100])
            queries.append((l, r, q))
        cases.append((a, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        a = [rng.randint(0, 10 ** 9) for _ in range(n)]
        m = 20000
        queries = []
        for _ in range(m):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            q = rng.randint(0, 100)
            queries.append((l, r, q))
        cases.append((a, queries))
    return cases
