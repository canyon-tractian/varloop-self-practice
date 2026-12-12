SPEC = '''
slope_budget_interval_chmax_sum_queries(a, updates, queries)

You are given an integer array a of length n. A range chmax-by-slope update is a tuple
(l, r, m, c), inclusive 0-based indices, meaning that for every i in [l, r],
a[i] is replaced by max(a[i], m * i + c). Updates are applied in the order given.
After all updates, answer each query tuple (l, r) by returning the sum of a[i]
for i in [l, r]. Return a list of integers, one per query, in query order.

Rules:
- 0 <= n <= 100000.
- len(updates) <= 10000 and len(queries) <= 10000.
- All indices are valid and l <= r.
- -10^18 <= a[i] <= 10^18, -10^9 <= m <= 10^9, -10^18 <= c <= 10^18.
- Ties keep the existing value; the resulting value is the same either way.
- Empty input returns [].
- The solution must handle the largest sizes in about a second.

Worked example:
a = [1, 2, 3, 4]
updates = [(0, 3, 10, 0)]
queries = [(0, 3), (1, 2)]
returns [61, 30]
'''

ENTRY = "slope_budget_interval_chmax_sum_queries"

def brute(a, updates, queries):
    arr = list(a)
    for l, r, m, c in updates:
        for i in range(l, r + 1):
            v = m * i + c
            if v > arr[i]:
                arr[i] = v
    out = []
    for l, r in queries:
        out.append(sum(arr[l:r + 1]))
    return out

def gen_small(rng):
    cases = [
        ([], [], []),
        ([5], [], [(0, 0)]),
        ([5], [(0, 0, 3, 4)], [(0, 0)]),
        ([5], [(0, 0, 3, 10)], [(0, 0)]),
        ([1, 2, 3], [(0, 2, 1, 0)], [(0, 2)]),
        ([1, 2, 3], [(0, 2, 5, -10)], [(0, 2)]),
        ([1, 2, 3], [(0, 2, 5, 0)], [(0, 2)]),
        ([7, 7, 7], [(0, 2, 0, 7)], [(0, 2)]),
        ([7, 7, 7], [(0, 2, 0, 8)], [(0, 2)]),
        ([0, 0, 0, 0], [(1, 2, 2, 1)], [(0, 3), (1, 2)]),
        ([3, 1, 4, 1, 5], [(0, 4, -1, 10)], [(0, 4)]),
        ([9, 8, 7, 6, 5], [(1, 3, 2, -100)], [(0, 4), (1, 3)]),
        ([2, 2, 2], [(0, 2, 0, 2), (0, 2, 0, 3)], [(0, 2)]),
        ([5, 5, 5], [(0, 2, 0, 5), (0, 2, 0, 4)], [(0, 2)]),
        ([1, 2, 3, 4, 5], [(0, 4, 1, -2)], [(0, 4), (2, 4)]),
        ([10, 20, 30], [(0, 2, -5, 100)], [(0, 2)]),
        ([4, 4, 4, 4], [(1, 2, 3, -1)], [(0, 3), (1, 2)]),
        ([6, 1, 6, 1], [(0, 3, 1, 0)], [(0, 3)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        a = [rng.randint(-20, 20) for _ in range(n)]
        if n == 0:
            updates, queries = [], []
        else:
            u = rng.randint(0, 4)
            updates = []
            for _ in range(u):
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                m = rng.randint(-5, 5)
                c = rng.randint(-20, 20)
                updates.append((l, r, m, c))
            q = rng.randint(0, 4)
            queries = []
            for _ in range(q):
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                queries.append((l, r))
        cases.append((a, updates, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        a = [rng.randint(-10**18, 10**18) for _ in range(n)]
        updates = []
        for _ in range(10000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            m = rng.randint(-10**9, 10**9)
            c = rng.randint(-10**18, 10**18)
            updates.append((l, r, m, c))
        queries = []
        for _ in range(10000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append((l, r))
        cases.append((a, updates, queries))
    return cases
