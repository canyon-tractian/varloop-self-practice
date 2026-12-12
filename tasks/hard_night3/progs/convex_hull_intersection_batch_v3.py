SPEC = '''
convex_hull_intersection_batch_v3(n, lines, queries)

Domain: integer x = 0, 1, ..., n.
Define f_0(x) = 0. For i = 1..len(lines), let (a_i, b_i) = lines[i - 1], and
    f_i(x) = max(f_{i - 1}(x), a_i * x + b_i).
Thus each f_i is convex piecewise-linear on the integer domain and f_0 <= f_1 <= ... pointwise.
Queries are pairs (i, j) with 0 <= i <= j <= len(lines). For each query return the integer depth
    min_{x integer, 0 <= x <= n} (f_j(x) - f_i(x)).
Return a list of integers, one per query, in query order.

Limits: 0 <= n <= 200000; 0 <= len(lines) <= 200; 0 <= len(queries) <= 200;
a_i in [-1000, 1000]; b_i in [-1000000, 1000000].
The largest inputs must be handled in about one second.

Worked example:
convex_hull_intersection_batch_v3(2, [(0, 5), (0, 10)], [(0, 2), (1, 2)])
returns [10, 5].
'''

ENTRY = "convex_hull_intersection_batch_v3"

def brute(n, lines, queries):
    def value(i, x):
        cur = 0
        for a, b in lines[:i]:
            cur = max(cur, a * x + b)
        return cur

    out = []
    for i, j in queries:
        best = None
        for x in range(n + 1):
            d = value(j, x) - value(i, x)
            if best is None or d < best:
                best = d
        out.append(0 if best is None else best)
    return out

def gen_small(rng):
    cases = [
        (0, [], [(0, 0)]),
        (0, [], []),
        (1, [(0, 0)], [(0, 1)]),
        (2, [(1, -1), (-1, 1)], [(0, 2), (1, 2), (0, 1)]),
        (3, [(0, 5)], [(0, 1)]),
        (4, [(2, -10)], [(0, 1)]),
        (5, [(-3, 7), (4, -2)], [(0, 2), (1, 2), (0, 1)]),
        (6, [(0, 0), (0, 0)], [(0, 2)]),
        (7, [(1, 0), (1, 0)], [(0, 2)]),
        (8, [(-1, 3)], [(0, 1)]),
        (9, [(5, -20), (-5, 20)], [(0, 2), (1, 2)]),
        (10, [(0, 1), (0, 2), (0, 3)], [(0, 3), (1, 3), (2, 3)]),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        m = rng.randint(0, 3)
        lines = [(rng.randint(-3, 3), rng.randint(-5, 5)) for _ in range(m)]
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            i = rng.randint(0, m)
            j = rng.randint(i, m)
            queries.append((i, j))
        cases.append((n, lines, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        m = 200
        lines = [
            (rng.randint(-1000, 1000), rng.randint(-1000000, 1000000))
            for _ in range(m)
        ]
        queries = []
        for _ in range(200):
            i = rng.randint(0, m)
            j = rng.randint(i, m)
            queries.append((i, j))
        cases.append((n, lines, queries))
    return cases
