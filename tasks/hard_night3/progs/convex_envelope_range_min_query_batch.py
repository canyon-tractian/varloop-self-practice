import bisect
import random

SPEC = '''
Task: convex_envelope_range_min_query_batch(n, a, updates, queries)

You are given n points P_i = (i, a_i), for i = 0, ..., n-1.
Apply the updates in the given order. Each update (l, r, delta) adds delta
to a_i for every i with l <= i <= r. After all updates, compute the lower
convex envelope g of the resulting points: the unique convex function on
[0, n-1] whose graph is the lower boundary of the convex hull of the points.
Equivalently, g is piecewise linear, g(i) <= a_i for every integer i, and
g is the greatest convex function with that property. For a query x in
[0, n-1], return g(x).

Return a list of floats, one per query, in query order.

Rules:
- n is between 0 and 150000.
- a has length n.
- updates has length at most 150000. Each update is (l, r, delta) with
  0 <= l <= r <= n-1 and delta a finite float.
- queries has length at most 150000. Each query is a finite float in
  [0, n-1].
- All inputs are finite. Collinear points are ties and may be omitted from
  the hull.
- The largest inputs must be handled in about one second.

Worked example:
convex_envelope_range_min_query_batch(3, [0, -5, 0], [], [0.5, 1.0, 2.0])
returns [-2.5, -5.0, 0.0].
'''

ENTRY = "convex_envelope_range_min_query_batch"

def brute(n, a, updates, queries):
    a = list(a)
    for l, r, delta in updates:
        for i in range(l, r + 1):
            a[i] += delta
    if n == 0:
        return []
    pts = [(i, a[i]) for i in range(n)]
    h = []
    for i, p in enumerate(pts):
        while len(h) >= 2:
            p0 = pts[h[-2]]
            p1 = pts[h[-1]]
            cross = (p1[0] - p0[0]) * (p[1] - p0[1]) - (p1[1] - p0[1]) * (p[0] - p0[0])
            if cross <= 0:
                h.pop()
            else:
                break
        h.append(i)
    xs = [i for i in h]
    ys = [a[i] for i in h]
    out = []
    for x in queries:
        if x <= xs[0]:
            out.append(float(ys[0]))
            continue
        if x >= xs[-1]:
            out.append(float(ys[-1]))
            continue
        j = bisect.bisect_right(xs, x) - 1
        if j < 0:
            j = 0
        if j >= len(xs) - 1:
            j = len(xs) - 2
        x0, x1 = xs[j], xs[j + 1]
        y0, y1 = ys[j], ys[j + 1]
        if x1 == x0:
            y = y0
        else:
            y = y0 + (y1 - y0) * (x - x0) / (x1 - x0)
        out.append(float(y))
    return out

def gen_small(rng):
    cases = [
        (0, [], [], []),
        (1, [5], [], [0.0]),
        (1, [5], [(0, 0, 3)], [0.0]),
        (2, [1, 2], [], [0.5]),
        (3, [0, -5, 0], [], [0.5, 1.0, 2.0]),
        (3, [0, 10, 0], [], [0.5, 1.0, 2.0]),
        (4, [0, -6, -10, 4], [], [0.5, 1.5, 3.0]),
        (3, [1, 1, 1], [], [0.5, 1.5]),
        (4, [0, 0, 0, 0], [(0, 3, 2)], [0.5, 2.5]),
        (5, [0, 1, 2, 3, 4], [], [2.5]),
        (5, [4, 3, 2, 1, 0], [], [2.5]),
        (4, [0, 5, 0, 5], [(0, 3, -10)], [0.5, 1.5, 2.5]),
        (3, [0, 0, 0], [(0, 0, 5), (2, 2, 5)], [1.0]),
        (6, [0, -1, -2, -3, -2, -1], [], [2.5, 3.5]),
    ]
    for _ in range(16):
        n = rng.randint(0, 7)
        a = [rng.randint(-5, 5) for _ in range(n)]
        updates = []
        for _ in range(rng.randint(0, 3)):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            updates.append((l, r, rng.randint(-3, 3)))
        if n == 0:
            queries = []
        else:
            queries = [rng.uniform(0, n - 1) for _ in range(rng.randint(0, 4))]
        cases.append((n, a, updates, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150000
        a = [rng.randint(-1000, 1000) for _ in range(n)]
        updates = []
        for _ in range(150000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            updates.append((l, r, rng.randint(-5, 5)))
        queries = [rng.uniform(0, n - 1) for _ in range(150000)]
        cases.append((n, a, updates, queries))
    return cases
