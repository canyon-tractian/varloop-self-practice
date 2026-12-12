SPEC = '''
offline_range_quantile_xor_budget(a, queries)

Given a list a of n integers and a list queries of tuples (l, r, k, b), answer each query independently.

For query (l, r, k, b):
- Consider the subarray S = a[l:r+1], using inclusive 0-based indices.
- If the query is invalid, S is empty, or k is not between 1 and len(S), append -1.
- Otherwise let x be the kth smallest element of S, with 1-based rank.
- Among all y in S, choose the smallest y such that (x XOR y) <= b. Return y.
- If no such y exists, append -1.

Return a list of integers, one per query, in the same order as queries.

Limits: n <= 3000, len(queries) <= 3000, 0 <= a[i] <= 10^9, 0 <= b <= 10^9, and l <= r. A correct solution must handle the largest inputs in about one second.

Example:
a = [5, 1, 9, 3]
queries = [(0, 3, 2, 4), (0, 3, 1, 0), (1, 2, 2, 100)]
sorted(a) = [1, 3, 5, 9]
Query 1: x = 3; smallest y with (3 XOR y) <= 4 is y = 1, so return 1.
Query 2: x = 1; b = 0 forces y = 1, so return 1.
Query 3: S = [1, 9], x = 9; b = 100 allows y = 1, so return 1.
Return [1, 1, 1].
'''

ENTRY = "offline_range_quantile_xor_budget"


def brute(a, queries):
    res = []
    for q in queries:
        l, r, k, b = q
        if not isinstance(l, int) or not isinstance(r, int) or not isinstance(k, int) or not isinstance(b, int):
            res.append(-1)
            continue
        if l < 0 or r >= len(a) or l > r or k < 1 or b < 0:
            res.append(-1)
            continue
        S = list(a[l:r + 1])
        if not S or k > len(S):
            res.append(-1)
            continue
        x = sorted(S)[k - 1]
        best = None
        for y in S:
            if (x ^ y) <= b:
                if best is None or y < best:
                    best = y
        res.append(best if best is not None else -1)
    return res


def gen_small(rng):
    cases = [
        ([], [(0, -1, 1, 0)]),
        ([7], [(0, 0, 1, 0)]),
        ([5, 1, 9, 3], [(0, 3, 2, 4)]),
        ([5, 1, 9, 3], [(0, 3, 1, 0)]),
        ([5, 1, 9, 3], [(0, 3, 4, 100)]),
        ([5, 1, 9, 3], [(1, 2, 2, 100)]),
        ([3, 3, 3], [(0, 2, 2, 0)]),
        ([3, 3, 3], [(0, 2, 3, 5)]),
        ([10, 20, 30, 40], [(0, 3, 2, 0)]),
        ([10, 20, 30, 40], [(0, 3, 2, 1000)]),
        ([0, 0, 0], [(0, 2, 1, 0)]),
        ([8, 9], [(0, 1, 1, 0)]),
        ([8, 9], [(0, 1, 2, 100)]),
        ([1, 2, 4, 8, 16], [(0, 4, 3, 3)]),
        ([1, 2, 4, 8, 16], [(0, 4, 3, 7)]),
        ([1, 2, 4, 8, 16], [(0, 4, 3, 8)]),
        ([5, 5, 5, 1], [(0, 3, 4, 0)]),
        ([5, 5, 5, 1], [(0, 3, 1, 100)]),
        ([2, 4, 6, 8], [(0, 3, 5, 10)]),
        ([2, 4, 6, 8], [(0, 3, 0, 10)]),
        ([2, 4, 6, 8], [(2, 1, 1, 10)]),
        ([2, 4, 6, 8], [(0, 3, 2, -1)]),
        ([15, 7, 11], [(0, 2, 2, 1)]),
        ([15, 7, 11], [(0, 2, 2, 2)]),
        ([15, 7, 11], [(0, 2, 2, 4)]),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 20) for _ in range(n)]
        qs = []
        for _ in range(rng.randint(0, 5)):
            if n == 0:
                qs.append((0, -1, 1, rng.randint(0, 20)))
                continue
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            k = rng.randint(1, n + 1)
            b = rng.randint(0, 20)
            qs.append((l, r, k, b))
        cases.append((a, qs))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 3000
        a = [rng.randint(0, 10 ** 9) for _ in range(n)]
        qs = []
        for _ in range(3000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            k = rng.randint(1, r - l + 2)
            b = rng.randint(0, 10 ** 9)
            qs.append((l, r, k, b))
        cases.append((a, qs))
    return cases
