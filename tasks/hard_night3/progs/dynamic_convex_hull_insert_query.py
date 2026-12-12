import random

SPEC = '''
dynamic_convex_hull_insert_query(ops)

ops is a list of operations, applied in order. Each operation is a tuple:
  ("insert", x, y)  -- insert the point (x, y)
  ("query", x)      -- ask for the upper convex hull value at x

The upper convex hull of the currently inserted points is the upper boundary of
their convex hull. For query x, if x is outside the inserted x-range, the
answer is None; otherwise the answer is the y-coordinate of the upper hull at
x, computed by linear interpolation between adjacent hull vertices.

Return a list with one value per query operation, in query order. Values are
floats or None.

Rules:
  - Insert x-coordinates are distinct.
  - Coordinates and query x are integers in [-10^9, 10^9].
  - 1 <= len(ops) <= 150000.
  - The solution must handle the largest inputs in about one second.
  - brute() is only for small checks; it may be slow.

Worked example:
  ops = [("insert", 0, 0), ("insert", 1, 10), ("insert", 2, 0),
         ("query", 1), ("query", 3)]
  returns [10.0, None]
'''

ENTRY = "dynamic_convex_hull_insert_query"


def _cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _upper_hull(points):
    pts = sorted(points, key=lambda p: p[0])
    stack = []
    for p in pts:
        while len(stack) >= 2 and _cross(stack[-2], stack[-1], p) >= 0:
            stack.pop()
        stack.append(p)
    return stack


def _hull_y(points, x):
    if not points:
        return None
    hull = _upper_hull(points)
    if x < hull[0][0] or x > hull[-1][0]:
        return None
    for i in range(len(hull) - 1):
        x0, y0 = hull[i]
        x1, y1 = hull[i + 1]
        if x0 <= x <= x1:
            if x == x0:
                return float(y0)
            if x == x1:
                return float(y1)
            return float(y0 + (y1 - y0) * (x - x0) / (x1 - x0))
    return None


def brute(ops):
    points = []
    out = []
    for op in ops:
        if op[0] == "insert":
            points.append((op[1], op[2]))
        elif op[0] == "query":
            out.append(_hull_y(points, op[1]))
    return out


def gen_small(rng):
    cases = [
        ([],),
        ([("insert", 0, 0)],),
        ([("insert", 5, 7), ("query", 5)],),
        ([("insert", 0, 0), ("query", 0)],),
        ([("insert", 0, 0), ("insert", 1, 10), ("insert", 2, 0), ("query", 1)],),
        ([("insert", 0, 0), ("insert", 2, 0), ("query", -1), ("query", 3)],),
        ([("insert", 0, 0), ("insert", 1, 5), ("insert", 2, 10), ("query", 1)],),
        ([("insert", 0, 10), ("insert", 1, 0), ("insert", 2, 10), ("query", 1)],),
        ([("insert", 0, 0), ("insert", 2, 4), ("query", 1)],),
        ([("insert", 0, 0), ("insert", 1, 1), ("insert", 2, 2), ("query", 0), ("query", 2)],),
        ([("insert", 0, 5), ("insert", 1, 5), ("insert", 2, 5), ("query", 1)],),
        ([("insert", 0, 0), ("insert", 4, 0), ("insert", 2, 8), ("query", 2)],),
        ([("insert", 0, 0), ("insert", 1, 2), ("insert", 2, 1), ("insert", 3, 3), ("query", 2)],),
        ([("insert", 0, 0), ("insert", 1, 100), ("insert", 2, 0), ("query", 0), ("query", 2)],),
        ([("insert", 0, 0), ("insert", 1, 1), ("insert", 2, 1), ("insert", 3, 0), ("query", 1), ("query", 2)],),
    ]

    for _ in range(15):
        n_insert = rng.randint(1, 6)
        xs = rng.sample(range(0, 7), n_insert)
        pts = [(x, rng.randint(-5, 5)) for x in xs]
        ops = []
        for p in pts:
            ops.append(("insert", p[0], p[1]))
        for _ in range(rng.randint(0, 4)):
            ops.append(("query", rng.randint(-2, 7)))
        cases.append((ops,))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        insert_xs = rng.sample(range(-10**9, 10**9), 100000)
        ops = [("insert", x, rng.randint(-10**9, 10**9)) for x in insert_xs]
        ops += [("query", rng.randint(-10**9, 10**9)) for _ in range(50000)]
        rng.shuffle(ops)
        cases.append((ops,))
    return cases
