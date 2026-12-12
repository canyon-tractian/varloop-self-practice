import random

SPEC = '''
convex_hull_batch_dominance_queries(points, queries)

points: list of integer pairs (x, y), the lattice points whose convex hull is considered.
queries: list of integer pairs (x, y), the points to test.

Compute the convex hull of the distinct points in points. The hull is the list of hull vertices in counterclockwise order; duplicate points are ignored, and for collinear points the hull is the two endpoints of the segment.

A query q is dominated if there exists a hull vertex h = (hx, hy) such that hx <= qx and hy >= qy (weak dominance in the upper-left sense).

Return a list of booleans, one for each query, in the same order as queries.

Input size limits: 0 <= len(points) <= 200000, 0 <= len(queries) <= 200000, and all coordinates are integers in [-1000000000, 1000000000]. The solution must handle the largest sizes in about a second.

Worked example:
points = [(0, 10), (10, 0), (10, 10)]
queries = [(5, 5), (20, 20), (-1, -1)]
returns [True, False, False]
'''

ENTRY = "convex_hull_batch_dominance_queries"

def brute(points, queries):
    pts = sorted(set(points))

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    if len(pts) <= 1:
        hull = list(pts)
    else:
        lower = []
        for p in pts:
            while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
                lower.pop()
            lower.append(p)
        upper = []
        for p in reversed(pts):
            while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
                upper.pop()
            upper.append(p)
        hull = lower[:-1] + upper[:-1]

    result = []
    for q in queries:
        qx, qy = q
        result.append(any(hx <= qx and hy >= qy for hx, hy in hull))
    return result

def gen_small(rng):
    return [
        ([], [(0, 0)]),
        ([], []),
        ([(5, 5)], [(5, 5), (4, 6), (6, 4)]),
        ([(0, 0), (10, 10), (10, 0), (0, 10)], [(5, 5), (-1, -1), (20, 20)]),
        ([(1, 1), (1, 1), (2, 2)], [(2, 2), (0, 0)]),
        ([(0, 0), (1, 1), (2, 2), (3, 3)], [(2, 2), (0, 0), (3, 3), (1, 0)]),
        ([(0, 0), (0, 10), (10, 0), (10, 10)], [(0, 10), (10, 0), (10, 10), (0, 0)]),
        ([(-100, -100), (100, 100), (100, -100), (-100, 100)], [(0, 0), (-100, 100), (100, -100), (200, 200)]),
        ([(0, 0), (5, 5)], [(5, 5)]),
        ([(-50, 100), (50, -100)], [(0, 0)]),
        ([(-50, -100), (50, 100)], [(0, 0)]),
        ([(50, 100), (-50, -100)], [(0, 0)]),
        ([(1, 2), (3, 4)], []),
        ([(0, 0), (10, 0), (0, 10)], [(5, 5), (20, 20), (-1, -1), (0, 0)]),
        ([(0, 0), (10, 0), (10, 10), (5, 5)], [(5, 5), (9, 9), (11, 11)]),
        ([(0, 10), (10, 0), (10, 10)], [(5, 5)]),
        ([(0, 0), (0, 5), (5, 0), (5, 5)], [(0, 5), (5, 0), (5, 5), (0, 0)]),
        ([(0, 10), (10, 0)], [(0, 0)]),
        ([(0, 10), (10, 0)], [(5, 10)]),
        ([(0, 0), (10, 10)], [(5, 5)]),
        ([(-10, 20), (10, -20)], [(0, 0)]),
        ([(-10, -20), (10, 20)], [(0, 0)]),
        ([(10, 20), (-10, -20)], [(0, 0)]),
        ([(1, 2), (3, 4), (5, 6)], []),
        ([(7, 8)], [(8, 7), (6, 9)]),
        ([(0, 5), (10, 5)], [(5, 5), (20, 5), (-1, 5)]),
        ([(5, 0), (5, 10)], [(5, 5), (5, 20), (5, -1)]),
        ([(0, 0), (10, 0), (0, 10)], [(0, 10), (10, 0), (0, 0)]),
        ([(0, 10), (10, 10), (0, 0)], [(5, 5)]),
        ([(0, 0), (10, 10), (10, 0)], [(5, 5)]),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        points = [(rng.randint(-1000000000, 1000000000), rng.randint(-1000000000, 1000000000)) for _ in range(200000)]
        queries = [(rng.randint(-1000000000, 1000000000), rng.randint(-1000000000, 1000000000)) for _ in range(200000)]
        cases.append((points, queries))
    return cases
