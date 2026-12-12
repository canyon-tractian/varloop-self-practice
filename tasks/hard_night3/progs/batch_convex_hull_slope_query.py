import random

SPEC = '''
batch_convex_hull_slope_query(lines, queries)

Given a nonempty list `lines` of integer pairs `(slope, intercept)` and a list `queries` of integer x-coordinates, compute for each query x the minimal y-value among all lines at that x.

Return a list of integers, one value per query, in the same order as `queries`. If `queries` is empty, return an empty list. Ties are allowed; return the common minimal y-value.

Input limits: 1 <= len(lines) <= 100000, 0 <= len(queries) <= 100000, and all slopes, intercepts, and query x-coordinates are integers in [-1000000000, 1000000000]. The solution must handle the largest sizes in about one second.

Worked example:
lines = [(1, 0), (-1, 2)]
queries = [0, 1, 2]
At x=0: values are 0 and 2, minimum 0.
At x=1: values are 1 and 1, minimum 1.
At x=2: values are 2 and 0, minimum 0.
Return [0, 1, 0].
'''

ENTRY = "batch_convex_hull_slope_query"

def brute(lines, queries):
    result = []
    for x in queries:
        best = None
        for m, b in lines:
            y = m * x + b
            if best is None or y < best:
                best = y
        result.append(best)
    return result

def gen_small(rng):
    cases = [
        ([(1, 0)], []),
        ([(1, 0)], [0]),
        ([(1, 0)], [-5, 0, 7]),
        ([(1, 0), (-1, 2)], [0, 1, 2]),
        ([(2, 3), (2, 1)], [0, 10, -10]),
        ([(1, 5), (1, 5)], [3, -4]),
        ([(0, 7), (5, -2)], [0, 1, -1]),
        ([(-3, 10), (4, -1), (0, 100)], [0, 2, -3]),
        ([(1, 0), (1, 0), (-1, 4)], [2, 1, 0]),
        ([(10, -100), (-10, 100)], [0, 5, -5]),
        ([(1, 100), (2, 0), (3, -100)], [0, 1, 2, 3]),
        ([(5, 0), (-5, 0)], [0, 1, -1]),
        ([(1, 1), (2, 2), (3, 3)], [0, 1, 2]),
        ([(-1, -1), (-2, -2)], [0, 1, -1]),
        ([(7, 8)], [1000000, -1000000]),
        ([(1, 0), (2, 0), (3, 0), (4, 0)], [0, 1, 2]),
        ([(1, 10), (1, 20), (1, 30)], [5, -5]),
        ([(-2, 5), (2, 5)], [0, 1, -1]),
        ([(3, -4), (-3, 4)], [1, 2, 3]),
        ([(1, 0), (-1, 0), (0, 5)], [0, 10, -10]),
        ([(100, 0), (-100, 0)], [0, 1, -1]),
        ([(1, 2), (2, 1), (3, 0)], [0, 1, 2, 3]),
        ([(4, 4), (-4, 4), (0, -1)], [0, 2, -2]),
        ([(1, 0), (1, 1), (1, 2)], [100, -100]),
        ([(2, 2), (-2, 2), (0, 0)], [0, 1, -1]),
        ([(1, 1000000), (-1, -1000000)], [0, 1000000, -1000000]),
    ]
    # Add a few randomized small cases to exceed 25 tuples.
    for _ in range(5):
        n = rng.randint(1, 4)
        lines = [(rng.randint(-5, 5), rng.randint(-20, 20)) for _ in range(n)]
        q = rng.randint(0, 5)
        queries = [rng.randint(-10, 10) for _ in range(q)]
        cases.append((lines, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        q = 100000
        lines = [(rng.randint(-1000, 1000), rng.randint(-1000000, 1000000)) for _ in range(n)]
        queries = [rng.randint(-1000000, 1000000) for _ in range(q)]
        cases.append((lines, queries))
    return cases
