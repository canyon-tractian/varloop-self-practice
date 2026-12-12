import random

SPEC = '''
orthogonal_range_dominance_count(points, queries)

points is a list of tuples (x, y, w), where x and y are integers in [-10^9, 10^9] and w is an integer in [1, 10^9].
queries is a list of tuples (x1, x2, y1, y2), an inclusive rectangle with x1 <= x2, y1 <= y2, and all bounds in [-10^9, 10^9].

Return a list of integers, one count for each query, in the same order as queries.

For two distinct points p = (x, y, w) and q = (x', y', w'), p is a lexicographic dominator of q if and only if:
- (x, y) <=lex (x', y'), meaning x < x' or (x == x' and y <= y'); y is ignored when x < x', and
- w >= w'.

For a query rectangle, count ordered pairs (i, j) of distinct point indices such that both points lie inside the rectangle and point i is a lexicographic dominator of point j. Ties are counted according to these rules; equal-coordinate points with equal weights can dominate each other in both orders.

Input size limits: len(points) <= 1500 and len(queries) <= 1500. The largest allowed inputs must be handled in about one second.

Worked example:
points = [(1, 5, 10), (2, 1, 5), (2, 3, 20), (1, 7, 3)]
queries = [(1, 2, 1, 7), (2, 2, 1, 3)]
returns [2, 0].
'''

ENTRY = "orthogonal_range_dominance_count"


def brute(points, queries):
    answers = []
    for rect in queries:
        x1, x2, y1, y2 = rect
        inside = [
            p for p in points
            if x1 <= p[0] <= x2 and y1 <= p[1] <= y2
        ]
        count = 0
        for i in range(len(inside)):
            xi, yi, wi = inside[i]
            for j in range(len(inside)):
                if i == j:
                    continue
                xj, yj, wj = inside[j]
                lex_ok = (xi < xj) or (xi == xj and yi <= yj)
                if lex_ok and wi >= wj:
                    count += 1
        answers.append(count)
    return answers


def gen_small(rng):
    cases = [
        ([], []),
        ([], [(-1, 1, -1, 1)]),
        ([(0, 0, 1)], []),
        ([(0, 0, 1)], [(0, 0, 0, 0)]),
        ([(0, 0, 1)], [(1, 2, 1, 2)]),
        ([(5, 5, 10), (5, 5, 10)], [(5, 5, 5, 5)]),
        ([(5, 5, 10), (5, 5, 5)], [(5, 5, 5, 5)]),
        ([(1, 2, 3), (2, 1, 4)], [(0, 10, 0, 10)]),
        ([(1, 2, 9), (2, 1, 4)], [(0, 10, 0, 10)]),
        ([(2, 1, 5), (2, 3, 20)], [(2, 2, 1, 3)]),
        ([(1, 5, 10), (2, 1, 5), (2, 3, 20), (1, 7, 3)],
         [(1, 2, 1, 7), (2, 2, 1, 3)]),
        ([(0, 0, 1), (0, 0, 2), (1, 0, 1)], [(0, 1, 0, 0)]),
        ([(0, 0, 5), (0, 1, 5), (0, 2, 5)], [(0, 0, 0, 2)]),
        ([(0, 0, 5), (1, 0, 5), (2, 0, 5)], [(0, 2, 0, 0)]),
        ([(10**9, 10**9, 10**9), (-10**9, -10**9, 1)],
         [(-10**9, 10**9, -10**9, 10**9)]),
        ([(0, 0, 1)], [(0, 0, 0, 0), (1, 1, 1, 1)]),
        ([(0, 0, 1), (0, 1, 1)], [(0, 0, 0, 0), (0, 0, 0, 1)]),
        ([(3, 4, 5)], [(3, 3, 4, 4)]),
    ]
    for _ in range(12):
        n = rng.randint(0, 4)
        points = [
            (rng.randint(-3, 3), rng.randint(-3, 3), rng.randint(1, 5))
            for _ in range(n)
        ]
        m = rng.randint(0, 3)
        queries = []
        for _ in range(m):
            x1 = rng.randint(-4, 4)
            x2 = rng.randint(x1, 4)
            y1 = rng.randint(-4, 4)
            y2 = rng.randint(y1, 4)
            queries.append((x1, x2, y1, y2))
        cases.append((points, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1500
        m = 1500
        points = [
            (
                rng.randint(-10**9, 10**9),
                rng.randint(-10**9, 10**9),
                rng.randint(1, 10**9),
            )
            for _ in range(n)
        ]
        queries = []
        for _ in range(m):
            x1 = rng.randint(-10**9, 10**9)
            x2 = rng.randint(x1, 10**9)
            y1 = rng.randint(-10**9, 10**9)
            y2 = rng.randint(y1, 10**9)
            queries.append((x1, x2, y1, y2))
        cases.append((points, queries))
    return cases
