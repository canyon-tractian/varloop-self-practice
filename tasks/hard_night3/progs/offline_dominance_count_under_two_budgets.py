import random

SPEC = '''
offline_dominance_count_under_two_budgets(points, queries)

You are given:
- points: a list of n 4-element entries (x, y, w1, w2), where x and y are integers and w1, w2 are positive integers.
- queries: a list of m 4-element entries (X, Y, b1, b2), where X and Y are integers and b1, b2 are nonnegative integers.

For a point p = (x, y, w1, w2) and a query q = (X, Y, b1, b2), p dominates q and satisfies q's two budgets iff all of the following hold:
- x <= X
- y <= Y
- w1 <= b1
- w2 <= b2

Return a list of m integers: for each query, in query order, the number of points p that dominate that query and satisfy both budgets.

Input limits: 0 <= n, m <= 20000. Coordinates are integers in [-10^9, 10^9]. Weights are positive integers in [1, 10^9]. Budgets are nonnegative integers in [0, 10^9]. The solution must handle the largest sizes in about one second.

Worked example:
points = [(1, 2, 3, 4), (2, 1, 5, 6), (3, 3, 7, 8)]
queries = [(2, 2, 5, 5), (1, 1, 1, 1)]
returns [1, 0]
'''

ENTRY = "offline_dominance_count_under_two_budgets"


def brute(points, queries):
    answers = []
    for q in queries:
        X, Y, b1, b2 = q
        count = 0
        for p in points:
            x, y, w1, w2 = p
            if x <= X and y <= Y and w1 <= b1 and w2 <= b2:
                count += 1
        answers.append(count)
    return answers


def gen_small(rng):
    cases = [
        ([], []),
        ([], [(0, 0, 0, 0)]),
        ([(1, 2, 3, 4)], []),
        ([(1, 2, 3, 4)], [(1, 2, 3, 4)]),
        ([(1, 2, 3, 4)], [(0, 0, 0, 0)]),
        ([(5, 5, 5, 5)], [(5, 5, 5, 5)]),
        ([(5, 5, 5, 5)], [(4, 5, 5, 5)]),
        ([(5, 5, 5, 5)], [(5, 4, 5, 5)]),
        ([(5, 5, 5, 5)], [(5, 5, 4, 5)]),
        ([(5, 5, 5, 5)], [(5, 5, 5, 4)]),
        ([(5, 5, 5, 5)], [(5, 5, 6, 6)]),
        ([(-10, -10, 1, 1)], [(-10, -10, 1, 1)]),
        ([(-10, -10, 1, 1)], [(-11, -11, 1, 1)]),
        ([(10 ** 9, 10 ** 9, 10 ** 9, 10 ** 9)], [(10 ** 9, 10 ** 9, 10 ** 9, 10 ** 9)]),
        ([(10 ** 9, 10 ** 9, 10 ** 9, 10 ** 9)], [(10 ** 9 - 1, 10 ** 9, 10 ** 9, 10 ** 9)]),
        ([(0, 0, 1, 10 ** 9)], [(0, 0, 10 ** 9, 0)]),
        ([(0, 0, 1, 10 ** 9)], [(0, 0, 10 ** 9, 10 ** 9)]),
        ([(2, 2, 2, 2), (2, 2, 2, 2)], [(2, 2, 2, 2)]),
    ]
    for _ in range(30):
        n = rng.randint(0, 4)
        m = rng.randint(0, 4)
        points = []
        for _ in range(n):
            points.append((
                rng.randint(-2, 3),
                rng.randint(-2, 3),
                rng.randint(1, 4),
                rng.randint(1, 4),
            ))
        queries = []
        for _ in range(m):
            queries.append((
                rng.randint(-2, 3),
                rng.randint(-2, 3),
                rng.randint(0, 4),
                rng.randint(0, 4),
            ))
        cases.append((points, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        m = 20000
        points = []
        for _ in range(n):
            points.append((
                rng.randint(0, 10 ** 9),
                rng.randint(0, 10 ** 9),
                rng.randint(1, 10 ** 9),
                rng.randint(1, 10 ** 9),
            ))
        queries = []
        for _ in range(m):
            queries.append((
                rng.randint(0, 10 ** 9),
                rng.randint(0, 10 ** 9),
                rng.randint(0, 10 ** 9),
                rng.randint(0, 10 ** 9),
            ))
        cases.append((points, queries))
    return cases
