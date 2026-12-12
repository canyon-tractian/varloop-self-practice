import random
from fractions import Fraction

SPEC = '''
convex_hull_point_query_stream(operations) -> list

operations is a list of operations, applied in order. Each operation is a list:
  ["add", x, y]                 insert point (x, y) into the current set
  ["query", qx, qy, m]          answer one query

For a query, consider every inserted point p = (px, py), excluding p == (qx, qy).
Define slope(q, p) as:
  +infinity if px == qx and py > qy
  -infinity if px == qx and py < qy
  (py - qy) / (px - qx) otherwise

A point is allowed iff slope(q, p) >= m, using exact rational arithmetic.
Among allowed points, return the point with maximal px; break ties by maximal py.
If no point is allowed, return None.

Return one answer per query operation, in query order. Each answer is either
None or [px, py].

Input limits: operations length up to 120000; coordinates and m are integers in
[-10^9, 10^9]. The three large tests together contain about 360000 operations and
must finish in about one second. Duplicate points are allowed and have no effect.
'''

ENTRY = "convex_hull_point_query_stream"

def brute(operations):
    pts = []
    answers = []
    for op in operations:
        if op[0] == "add":
            pts.append((op[1], op[2]))
            continue
        qx, qy, m = op[1], op[2], op[3]
        best = None
        for p in pts:
            px, py = p
            if p == (qx, qy):
                continue
            if px == qx:
                ok = py > qy
            else:
                ok = Fraction(py - qy, px - qx) >= Fraction(m)
            if not ok:
                continue
            key = (px, py)
            if best is None or key > best:
                best = key
        answers.append([best[0], best[1]] if best is not None else None)
    return answers

def gen_small(rng):
    ops = [
        [],
        [["add", 0, 0]],
        [["add", 0, 0], ["query", 0, 0, 0]],
        [["add", 1, 1], ["query", 0, 0, 0]],
        [["add", -1, 1], ["query", 0, 0, 0]],
        [["add", -1, -1], ["query", 0, 0, 0]],
        [["add", 0, 5], ["query", 0, 0, 0]],
        [["add", 0, -5], ["query", 0, 0, 0]],
        [["add", 1, 1], ["add", 1, 2], ["query", 0, 0, -10]],
        [["add", 1, 2], ["add", 1, 2], ["query", 0, 0, 0]],
        [["query", 0, 0, 0], ["add", 1, 1]],
        [["add", 1, 0], ["query", 0, 0, 5]],
        [["add", 1, 0], ["query", 0, 0, -5]],
        [["add", -1, 10], ["query", 0, 0, 1]],
        [["add", -1, -10], ["query", 0, 0, 1]],
        [["add", 10**9, 10**9], ["query", 0, 0, 0]],
        [["add", -10**9, -10**9], ["query", 0, 0, 0]],
        [["add", 1, -5], ["query", 0, 0, -10]],
        [["add", 1, 100], ["add", 2, -100], ["query", 0, 0, -1000]],
        [["add", 5, -100], ["add", 1, 100], ["query", 0, 0, 10]],
        [["add", 0, 100], ["add", 1, 0], ["query", 0, 0, 0]],
        [["add", 0, 0], ["add", 2, 3], ["query", 0, 0, 0]],
        [["add", 3, 4], ["query", 10, 10, 0]],
        [["add", -2, -3], ["query", 0, 0, 1]],
        [["add", -2, -3], ["query", 0, 0, 2]],
        [["add", 2, 5], ["query", 0, 0, 2]],
        [["add", 2, 5], ["query", 0, 0, 3]],
        [["add", 1, 1], ["query", 0, 0, 0], ["query", 0, 0, 0]],
        [["query", 0, 0, 0], ["add", 1, 1], ["query", 0, 0, 0]],
        [["add", 1, 0], ["query", 0, 0, 10**9]],
        [["add", 1, 0], ["query", 0, 0, -10**9]],
    ]
    return [(list(o),) for o in ops]

def gen_large(rng):
    tests = []
    for _ in range(3):
        operations = []
        for i in range(120000):
            if i < 60000 or rng.random() < 0.45:
                operations.append(["add", rng.randint(-10**9, 10**9), rng.randint(-10**9, 10**9)])
            else:
                operations.append(["query", rng.randint(-10**9, 10**9), rng.randint(-10**9, 10**9), rng.randint(-10**9, 10**9)])
        tests.append((operations,))
    return tests
