```python
import random
from collections import Counter
from fractions import Fraction

SPEC = '''
convex_hull_dynamic_envelope_query_batch(points, ops, queries)

points: list of [x, y] integer coordinates.
ops: list of ["add", x, y] or ["remove", x, y], applied in order.
queries: list of [k, x, y], where 0 <= k <= len(ops).
Return a list of booleans, one per query, in query order.

After processing the first k operations, let S be the current set of points, ignoring duplicates.
Compute the lower convex hull envelope of S: the lower chain from the leftmost x to the rightmost x.
For a query point (x, y):
- if S is empty, or x is outside [min_x(S), max_x(S)], return False;
- otherwise let y_env(x) be the lower hull y-value at x, using linear interpolation between adjacent lower hull vertices;
- return True iff y < y_env(x). Points exactly on the envelope return False.

Removing an absent point is a no-op. Adding an existing point does not change the set.
Limits: |points| <= 2000, |ops| <= 4000, |queries| <= 4000, coordinates in [-1000000, 1000000].
The solution must handle the largest sizes in about one second.

Worked example:
points = [[0, 0], [2, 0], [1, -1]]
ops = [["remove", 1, -1]]
queries = [[0, 1, -2], [1, 1, 0], [1, 1, 1]]
returns [True, False, False]
'''

ENTRY = "convex_hull_dynamic_envelope_query_batch"

def brute(points, ops, queries):
    def cross(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])

    def lower_hull(pts):
        pts = sorted(set(pts))
        if len(pts) <= 2:
            return pts
        lower = []
        for p in pts:
            while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
                lower.pop()
            lower.append(p)
        return lower

    def y_env(lower, x):
        if x < lower[0][0] or x > lower[-1][0]:
            return None
        if x == lower[0][0]:
            return Fraction(lower[0][1], 1)
        if x == lower[-1][0]:
            return Fraction(lower[-1][1], 1)
        for i in range(len(lower) - 1):
            p, q = lower[i], lower[i + 1]
            if p[0] <= x <= q[0]:
                if q[0] == p[0]:
                    return Fraction(min(p[1], q[1]), 1)
                t = Fraction(x - p[0], q[0] - p[0])
                return Fraction(p[1], 1) + (Fraction(q[1], 1) - Fraction(p[1], 1)) * t
        return None

    def below(pts, x, y):
        if not pts:
            return False
        lower = lower_hull(pts)
        env = y_env(lower, x)
        if env is None:
            return False
        return Fraction(y, 1) < env

    out = []
    for q in queries:
        k, x, y = q
        cnt = Counter(tuple(p) for p in points)
        for op in ops[:k]:
            key = (op[1], op[2])
            if op[0] == "add":
                cnt[key] += 1
            else:
                if cnt.get(key, 0) > 0:
                    cnt[key] -= 1
                    if cnt[key] == 0:
                        del cnt[key]
        out.append(below(list(cnt.keys()), x, y))
    return out

def gen_small(rng):
    cases = [
        ([], [], [[0, 0, 0]]),
        ([[5, 7]], [], [[0, 5, 6], [0, 5, 7], [0, 5, 8]]),
        ([[0, 0], [10, 0]], [], [[0, 5, -1], [0, 5, 0], [0, 5, 1]]),
        ([[0, 0], [2, 0], [1, -1]], [], [[0, 1, -2], [0, 1, -1], [0, 1, 0]]),
        ([[0, 0], [2, 0], [1, -1]], [["remove", 1, -1]], [[1, 1, -1], [1, 1, 0]]),
        ([[0, 0], [10, 0]], [], [[0, -1, -100], [0, 11, -100]]),
        ([[1, 1]], [["remove", 1, 1]], [[1, 1, 0]]),
        ([[0, 0], [1, 1], [2, 0]], [], [[0, 1, 0], [0, 1, 1]]),
        ([[0, 0], [1, 1], [2, 2]], [], [[0, 1, 0], [0, 1, 1]]),
        ([[0, 0], [0, 5], [10, 0]], [], [[0, 0, -1], [0, 0, 0], [0, 0, 5]]),
        ([[0, 0], [2, 0]], [["add", 1, -5]], [[0, 1, -10], [1, 1, -6]]),
        ([[0, 0], [2, 0], [1, -5]], [["remove", 1, -5]], [[1, 1, -6], [1, 1, 0]]),
        ([[0, 0], [4, 0], [2, -2]], [], [[0, 2, -3], [0, 2, -2], [0, 2, -1]]),
        ([[0, 0], [1, 0], [2, 0], [3, 0]], [], [[0, 1, -1], [0, 2, -1]]),
        ([[0, 0], [10, 0], [5, 5]], [], [[0, 5, 4], [0, 5, 5], [0, 5, 6]]),
        ([[0, 0], [10, 0], [5, -5]], [], [[0, 5, -6], [0, 5, -5], [0, 5, -4]]),
        ([[0, 0], [10, 0]], [["add", 5, -10], ["remove", 5, -10]], [[2, 5, -20]]),
        ([[0, 0], [10, 0]], [["add", 5, -10]], [[1, 5, -20], [1, 5, -10]]),
        ([[0, 0], [10, 0]], [["remove", 5, -10]], [[1, 5, -20]]),
        ([[0, 0], [10, 0]], [["add", 0, -5]], [[1, 0, -6], [1, 0, -5]]),
        ([[0, 0], [10, 0]], [["add", 10, -5]], [[1, 10, -6], [1, 10, -5]]),
        ([[0, 0], [10, 0]], [["add", 5, -1]], [[1, 5, -2], [1, 5, -1]]),
        ([[0, 0], [10, 0]], [["add", 5, 1]], [[1, 5, -1], [1, 5, 1]]),
        ([[0, 0], [10, 0]], [["add", 5, -1], ["remove", 5, -1]], [[2, 5, -2]]),
        ([[0, 0], [10, 0]], [["add", 5, -1]], [[1, 5, -2], [1, 5, 0]]),
    ]
    while len(cases) < 28:
        n = rng.randint(0, 5)
        pts = [[rng.randint(-3, 3), rng.randint(-3, 3)] for _ in range(n)]
        m = rng.randint(0, 5)
        ops = []
        for _ in range(m):
            if rng.random() < 0.5:
                ops.append(["add", rng.randint(-3, 3), rng.randint(-3, 3)])
            else:
                ops.append(["remove", rng.randint(-3, 3), rng.randint(-3, 3)])
        nq = rng.randint(1, 4)
        queries = [[rng.randint(0, len(ops)), rng.randint(-4, 4), rng.randint(-4, 4)] for _ in range(nq)]
        cases.append((pts, ops, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n, m, nq = 1800, 3500, 3500
        pts = [[rng.randint(-1000, 1000), rng.randint(-1000, 1000)]