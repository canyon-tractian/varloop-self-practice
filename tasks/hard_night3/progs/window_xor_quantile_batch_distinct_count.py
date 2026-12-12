SPEC = '''window_xor_quantile_batch_distinct_count(a, queries)

Given a list a of n integers and a list queries of q tuples (l, r, p, pivot), answer every query offline.

For query (l, r, p, pivot), consider the inclusive window S = a[l:r+1].
- distinct_count = number of distinct values in S.
- XOR quantile: form the multiset T = { x XOR pivot : x in S }. Sort T ascendingly as t_1 <= ... <= t_m, where m = r - l + 1. Let rank = max(1, ceil(p * m)). The XOR quantile is t_rank. Thus p = 0 returns the minimum of T, and p = 1 returns the maximum of T.

Return a list of q tuples (xor_quantile, distinct_count), in the same order as queries.

Input limits: 0 <= n <= 150000, 0 <= q <= 150000, 0 <= a_i < 2^18, 0 <= pivot < 2^18, 0 <= p <= 1, and 0 <= l <= r < n for every query. The solution must handle the largest sizes in about a second.

Worked example:
a = [1, 2, 3, 4]
queries = [(0, 3, 0.5, 0), (0, 1, 1.0, 3)]
For the first query, T = [1, 2, 3, 4], m = 4, rank = ceil(0.5 * 4) = 2, so xor_quantile = 2 and distinct_count = 4.
For the second query, S = [1, 2], T = [1 ^ 3, 2 ^ 3] = [2, 1], sorted T = [1, 2], m = 2, rank = ceil(1.0 * 2) = 2, so xor_quantile = 2 and distinct_count = 2.
Return [(2, 4), (2, 2)].
'''

ENTRY = "window_xor_quantile_batch_distinct_count"

def brute(a, queries):
    out = []
    for l, r, p, pivot in queries:
        window = a[l:r + 1]
        distinct = len(set(window))
        t = sorted(x ^ pivot for x in window)
        m = len(t)
        rank = max(1, math.ceil(p * m))
        out.append((t[rank - 1], distinct))
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([5], [(0, 0, 0.5, 7)]),
        ([5], [(0, 0, 0.0, 5)]),
        ([5], [(0, 0, 1.0, 5)]),
        ([3, 3, 3], [(0, 2, 0.5, 0)]),
        ([3, 3, 3], [(0, 2, 1.0, 3)]),
        ([4, 4], [(0, 1, 0.5, 4)]),
        ([1, 2, 3, 4], [(0, 3, 0.5, 0), (0, 1, 1.0, 3)]),
        ([0, 1, 2, 3, 4, 5], [(0, 5, 0.0, 6), (0, 5, 1.0, 6)]),
        ([7, 7, 1, 2], [(0, 3, 0.25, 5), (1, 2, 0.75, 2)]),
        ([2, 2, 2, 2], [(0, 3, 0.5, 2)]),
        ([9, 8, 7, 6, 5], [(2, 4, 0.5, 9), (0, 2, 0.5, 0)]),
    ]
    for _ in range(18):
        n = rng.randrange(0, 9)
        a = [rng.randrange(0, 8) for _ in range(n)]
        q = rng.randrange(0, 9)
        queries = []
        for _ in range(q):
            if n == 0:
                break
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            p = rng.choice([0.0, 0.25, 0.5, 0.75, 1.0, rng.random()])
            pivot = rng.randrange(0, 8)
            queries.append((l, r, p, pivot))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 140000
        a = [rng.randrange(1 << 17) for _ in range(n)]
        q = 140000
        queries = []
        for _ in range(q):
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            p = rng.choice([0.0, 0.25, 0.5, 0.75, 1.0, rng.random()])
            pivot = rng.randrange(1 << 17)
            queries.append((l, r, p, pivot))
        cases.append((a, queries))
    return cases
