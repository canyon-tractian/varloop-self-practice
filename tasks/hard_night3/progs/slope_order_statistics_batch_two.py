import random
import math
from fractions import Fraction

SPEC = '''
slope_order_statistics_batch_two(points, queries)

points: list of integer coordinate pairs (x, y).
queries: list of triples (ox, oy, k).

For each query, consider every point (x, y). Let dx = x - ox and dy = y - oy.
If dx == 0, the point contributes no slope, including the case dx == 0 and dy == 0.
Otherwise the slope is dy / dx, computed exactly as a rational number.

Return a list with one entry per query, in query order.
Each entry is either None or a tuple (p, q), where q > 0, gcd(abs(p), q) == 1, and the slope equals p / q.
For slope 0 return (0, 1). For a negative slope p is negative.
If k is not an integer in [1, number_of_contributing_points], return None for that query.

Input size limits: 0 <= len(points) <= 4000, 0 <= len(queries) <= 4000, coordinates are integers in [-10^9, 10^9], and k is an integer.
The solution must handle the largest sizes in about a second.

Worked example:
points = [(1, 2), (2, 4), (3, 6), (4, 1)]
queries = [(0, 0, 1), (0, 0, 2), (0, 0, 3), (0, 0, 4), (0, 0, 5)]
slopes from (0, 0) are 2, 2, 2, 1/4.
Sorted slopes are 1/4, 2, 2, 2.
Return [(1, 4), (2, 1), (2, 1), (2, 1), None].
'''

ENTRY = "slope_order_statistics_batch_two"


def brute(points, queries):
    out = []
    for ox, oy, k in queries:
        vals = []
        for x, y in points:
            dx = x - ox
            dy = y - oy
            if dx == 0:
                continue
            vals.append(Fraction(dy, dx))
        if not isinstance(k, int) or isinstance(k, bool):
            out.append(None)
            continue
        if k < 1 or k > len(vals):
            out.append(None)
            continue
        vals.sort()
        f = vals[k - 1]
        out.append((f.numerator, f.denominator))
    return out


def gen_small(rng):
    cases = [
        ([], [(0, 0, 1)]),
        ([(1, 2)], [(0, 0, 1)]),
        ([(1, 2)], [(1, 2, 1)]),
        ([(1, 2)], [(1, 0, 1)]),
        ([(1, 2), (2, 4)], [(0, 0, 1), (0, 0, 2)]),
        ([(1, 1), (2, 1), (3, 1)], [(0, 0, 1), (0, 0, 2), (0, 0, 3)]),
        ([(1, -1), (2, 1), (3, -2)], [(0, 0, 1), (0, 0, 2), (0, 0, 3)]),
        ([(0, 5), (1, 1)], [(0, 0, 1), (0, 0, 2)]),
        ([(1, 2), (2, 4), (3, 6)], [(0, 0, 1), (0, 0, 2), (0, 0, 3)]),
        ([(0, 0), (2, 2)], [(1, 1, 1), (1, 1, 2)]),
        ([(1, 0), (2, 0), (3, 0)], [(0, 5, 1), (0, 5, 2), (0, 5, 3)]),
        ([(1, 2), (2, 1), (3, 3)], [(0, 0, 1), (0, 0, 2), (0, 0, 3), (0, 0, 4)]),
        ([(5, 5)], [(5, 5, 1)]),
        ([(5, 6)], [(5, 5, 1)]),
        ([(1, 2), (2, 3), (3, 5), (4, 7)], [(0, 0, 2)]),
        ([(-1, 1), (1, 1), (2, 2)], [(0, 0, 1), (0, 0, 2), (0, 0, 3)]),
        ([(2, 4), (4, 2), (1, 1)], [(0, 0, 1), (0, 0, 2), (0, 0, 3)]),
        ([(1, 1), (1, 2), (2, 1)], [(1, 0, 1), (1, 0, 2), (1, 0, 3)]),
        ([(0, 1), (1, 0), (2, 2)], [(0, 0, 1), (0, 0, 2), (0, 0, 3)]),
        ([(3, 4), (4, 3), (5, 12)], [(0, 0, 1), (0, 0, 2), (0, 0, 3)]),
    ]
    while len(cases) < 28:
        n = rng.randint(0, 6)
        pts = [(rng.randint(-3, 3), rng.randint(-3, 3)) for _ in range(n)]
        m = rng.randint(1, 4)
        qs = [(rng.randint(-3, 3), rng.randint(-3, 3), rng.randint(1, max(1, n))) for _ in range(m)]
        cases.append((pts, qs))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 4000
        q = 4000
        pts = [(rng.randint(-1000, 1000), rng.randint(-1000, 1000)) for _ in range(n)]
        qs = [(rng.randint(-1000, 1000), rng.randint(-1000, 1000), rng.randint(1, n)) for _ in range(q)]
        cases.append((pts, qs))
    return cases
