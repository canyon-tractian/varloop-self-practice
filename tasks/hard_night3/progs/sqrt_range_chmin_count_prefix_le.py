import random

SPEC = '''
sqrt_range_chmin_count_prefix_le(n, a, queries)

You are given an array a of length n and a list of queries. Indices are 0-based and inclusive.
Queries are tuples:
- ("chmin", l, r, x): for every i in [l, r], set a[i] = min(a[i], x). Returns None.
- ("count_le", l, r, t): returns the number of i in [l, r] such that a[i] <= t.
- ("min", l, r): returns min(a[i] for i in [l, r]).

The function returns a list with one entry per query, in query order. chmin queries contribute None.

Input limits: 0 <= n <= 120000, 0 <= len(queries) <= 120000, 0 <= a[i] <= 10**9, 0 <= x, t <= 10**9, and l <= r. The solution must handle the largest sizes in about a second.

Worked example:
sqrt_range_chmin_count_prefix_le(5, [5, 1, 4, 1, 5], [("chmin", 0, 4, 2), ("count_le", 0, 4, 2), ("min", 0, 4), ("count_le", 1, 3, 1)])
returns [None, 5, 1, 2].
'''

ENTRY = "sqrt_range_chmin_count_prefix_le"

def brute(n, a, queries):
    arr = list(a)
    out = []
    for q in queries:
        typ = q[0]
        if typ == "chmin":
            _, l, r, x = q
            for i in range(l, r + 1):
                if arr[i] > x:
                    arr[i] = x
            out.append(None)
        elif typ == "count_le":
            _, l, r, t = q
            out.append(sum(1 for i in range(l, r + 1) if arr[i] <= t))
        elif typ == "min":
            _, l, r = q
            out.append(min(arr[l:r + 1]))
        else:
            raise ValueError("unknown query")
    return out

def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [5], [("count_le", 0, 0, 5), ("min", 0, 0)]),
        (3, [2, 2, 2], [("count_le", 0, 2, 2), ("min", 0, 2)]),
        (4, [10 ** 9, 0, 10 ** 9, 0], [("chmin", 0, 3, 1), ("count_le", 0, 3, 1), ("min", 0, 3)]),
        (5, [5, 1, 4, 1, 5], [("chmin", 0, 4, 2), ("count_le", 0, 4, 2), ("min", 0, 4), ("count_le", 1, 3, 1)]),
        (2, [3, 4], [("chmin", 0, 1, 10), ("min", 0, 1), ("count_le", 0, 1, 10)]),
        (2, [3, 4], [("chmin", 0, 1, 0), ("count_le", 0, 1, 0), ("min", 0, 1)]),
        (4, [1, 2, 3, 4], [("count_le", 1, 2, 2), ("min", 1, 2)]),
        (3, [7, 7, 7], [("chmin", 0, 2, 7), ("count_le", 0, 2, 7)]),
        (3, [7, 7, 7], [("chmin", 0, 2, 6), ("count_le", 0, 2, 6), ("min", 0, 2)]),
        (5, [9, 8, 7, 6, 5], [("chmin", 1, 3, 10), ("count_le", 0, 4, 10), ("min", 0, 4)]),
        (2, [0, 10 ** 9], [("count_le", 0, 1, 0), ("count_le", 0, 1, 10 ** 9)]),
    ]
    for _ in range(35):
        n = rng.randint(0, 8)
        a = [rng.choice([0, 1, 2, 5, 10 ** 9]) for _ in range(n)]
        queries = []
        if n > 0:
            for _ in range(rng.randint(0, 10)):
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                typ = rng.choice(["chmin", "count_le", "min"])
                if typ == "chmin":
                    queries.append(("chmin", l, r, rng.choice([0, 1, 2, 5, 10 ** 9])))
                elif typ == "count_le":
                    queries.append(("count_le", l, r, rng.choice([0, 1, 2, 5, 10 ** 9])))
                else:
                    queries.append(("min", l, r))
        cases.append((n, a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120000
        a = [rng.randint(0, 10 ** 9) for _ in range(n)]
        queries = []
        for _ in range(120000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            typ = rng.choice(["chmin", "chmin", "chmin", "count_le", "count_le", "count_le", "min", "min"])
            if typ == "chmin":
                queries.append(("chmin", l, r, rng.randint(0, 10 ** 9)))
            elif typ == "count_le":
                queries.append(("count_le", l, r, rng.randint(0, 10 ** 9)))
            else:
                queries.append(("min", l, r))
        cases.append((n, a, queries))
    return cases
