import random
from fractions import Fraction

SPEC = '''
kth_line_intersection_order_query(lines, queries)

You are given a list of lines, each given as a tuple (slope, intercept), meaning y = slope * x + intercept.
You are also given a list of queries, each given as a tuple (i, k).

For line i, consider every other line j != i. If lines i and j are not parallel and not coincident, they have exactly one finite intersection point. If they are parallel or coincident, they contribute no finite intersection point.

Order the intersection points on line i by:
1. increasing x-coordinate,
2. then increasing y-coordinate,
3. then increasing index j of the other line.

For query (i, k):
- if i is out of range, or k is not a positive integer, return None;
- otherwise find the kth intersection point in the order above;
- if there are fewer than k such points, return None;
- otherwise return the tuple (slope, intercept) of the other line that forms that intersection.

Return a list with one answer per query, in the same order as queries. Answers are tuples of integers or None.

Input size limits:
- 0 <= len(lines) <= 1000
- 0 <= len(queries) <= 200000
- slopes and intercepts are integers
- k is an integer
- all arithmetic must be exact

A solution must handle the largest allowed inputs in about one second.

Worked example:
lines = [(1, 0), (2, 1), (-1, 3)]
queries = [(0, 1), (0, 2), (1, 1), (2, 1), (0, 3)]
returns [(2, 1), (-1, 3), (1, 0), (2, 1), None]
'''

ENTRY = "kth_line_intersection_order_query"


def brute(lines, queries):
    n = len(lines)
    answers = []
    for query in queries:
        if not isinstance(query, (list, tuple)) or len(query) != 2:
            answers.append(None)
            continue
        i, k = query
        if not isinstance(i, int) or not isinstance(k, int):
            answers.append(None)
            continue
        if i < 0 or i >= n or k < 1:
            answers.append(None)
            continue
        mi, bi = lines[i]
        points = []
        for j in range(n):
            if j == i:
                continue
            mj, bj = lines[j]
            if mi == mj:
                continue
            x = Fraction(bj - bi, mi - mj)
            y = Fraction(mi) * x + Fraction(bi)
            points.append((x, y, j))
        points.sort(key=lambda item: (item[0], item[1], item[2]))
        if k > len(points):
            answers.append(None)
            continue
        j = points[k - 1][2]
        answers.append((lines[j][0], lines[j][1]))
    return answers


def gen_small(rng):
    cases = [
        ([], []),
        ([], [(0, 1)]),
        ([(1, 2)], [(0, 1), (0, 2), (0, 0), (1, 1), (-1, 1)]),
        ([(1, 0), (2, 1)], [(0, 1), (0, 2), (1, 1), (1, 2)]),
        ([(1, 0), (1, 5)], [(0, 1), (1, 1)]),
        ([(1, 2), (1, 2)], [(0, 1)]),
        ([(1, 0), (2, -1), (-1, 2)], [(0, 1), (0, 2), (0, 3), (1, 1), (2, 1)]),
        ([(1, 0), (2, 1), (-1, 3)], [(0, 1), (0, 2), (1, 1), (2, 1)]),
        ([(2, 0), (2, 0), (3, 1)], [(0, 1), (2, 1)]),
        ([(1, 0), (-1, 0), (0, 1)], [(0, 1), (0, 2), (1, 1), (2, 1)]),
        ([(1, 0), (2, 0), (3, 0)], [(0, 1), (0, 2), (0, 3)]),
        ([(1, 0), (2, 1), (3, 2)], [(0, 1), (0, 2), (1, 1), (2, 1)]),
        ([(1, 0), (2, 1), (3, 2), (4, 3)], [(0, 1), (0, 2), (0, 3), (1, 1), (2, 2), (3, 1)]),
        ([(1, 0), (2, 1), (3, 2), (4, 3)], [(0, 4), (0, 5), (0, -1)]),
        ([(1, 0), (2, 1), (3, 2), (4, 3)], [(4, 1), (-1, 1)]),
        ([(1, 0), (2, 1), (3, 2), (4, 3)], [(0, 1), (1, 1), (2, 1), (3, 1)]),
        ([(1, 0), (2, 1), (3, 2), (4, 3)], [(0, 2), (1, 2), (2, 2), (3, 2)]),
        ([(1, 0), (2, 1), (3, 2), (4, 3)], [(0, 3), (1, 3), (2, 3), (3, 3)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        lines = []
        for _ in range(n):
            lines.append((rng.randint(-2, 3), rng.randint(-3, 3)))
        queries = []
        for _ in range(rng.randint(0, 5)):
            queries.append((rng.randint(-1, n), rng.randint(-1, n + 2)))
        cases.append((lines, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1000
        slopes = list(range(1, n + 1))
        rng.shuffle(slopes)
        lines = [(slopes[i], rng.randint(-50, 50)) for i in range(n)]
        queries = []
        for _ in range(200000):
            queries.append((rng.randint(0, n - 1), rng.randint(-1, n + 2)))
        cases.append((lines, queries))
    return cases
