import random

SPEC = '''
min_cost_interval_point_cover_with_capacities(intervals, points)

intervals: list of [l, r, w], where l and r are integers with 0 <= l <= r <= 10^9 and w is a positive integer weight.
points: list of [p, c, cap], where p is an integer with 0 <= p <= 10^9, c is a nonnegative integer cost, and cap is a positive integer capacity.

A point p covers an interval [l, r, w] iff l <= p <= r.
Choose a subset S of points, each point at most once, such that:
1. Every interval is covered by at least one point in S.
2. For every chosen point p, the sum of the weights of all intervals p covers is at most cap(p).

The cost of S is the sum of c(p) over p in S. Return the minimum possible cost as an integer, or -1 if no such subset exists.

Limits: len(intervals) <= 300, len(points) <= 300, and all numeric values are within the ranges above. The largest test instances are solvable in about a second by an efficient algorithm.

Worked example:
intervals = [[1, 10, 5], [2, 8, 3]]
points = [[5, 4, 10], [1, 1, 1], [10, 1, 1]]
Return 4: choose point 5, which covers both intervals, has total covered weight 8 <= 10, and costs 4.
'''

ENTRY = "min_cost_interval_point_cover_with_capacities"

def brute(intervals, points):
    n = len(points)
    best = None
    for mask in range(1, 1 << n):
        chosen = [points[i] for i in range(n) if (mask >> i) & 1]
        ok = True
        for p, c, cap in chosen:
            total = 0
            for l, r, w in intervals:
                if l <= p <= r:
                    total += w
            if total > cap:
                ok = False
                break
        if not ok:
            continue
        for l, r, w in intervals:
            if not any(l <= p <= r for p, c, cap in chosen):
                ok = False
                break
        if not ok:
            continue
        cost = sum(c for p, c, cap in chosen)
        if best is None or cost < best:
            best = cost
    if intervals and best is None:
        return -1
    if best is None:
        return 0
    return best

def gen_small(rng):
    cases = [
        ([], []),
        ([], [(5, 1, 1)]),
        ([(1, 10, 1)], []),
        ([(1, 10, 1)], [(5, 7, 1)]),
        ([(1, 10, 5), (2, 8, 3)], [(5, 4, 10), (1, 1, 1), (10, 1, 1)]),
        ([(1, 10, 10)], [(5, 1, 5)]),
        ([(1, 10, 1)], [(2, 3, 1), (8, 3, 1)]),
        ([(5, 5, 1)], [(5, 9, 1)]),
        ([(5, 5, 1)], [(4, 9, 1)]),
        ([(1, 3, 2), (4, 6, 2)], [(2, 5, 10), (5, 5, 10)]),
        ([(1, 10, 1)], [(1, 2, 1), (10, 2, 1), (5, 1, 1)]),
        ([(1, 100, 1)], [(50, 0, 1)]),
        ([(1, 2, 1), (2, 3, 1)], [(2, 1, 2)]),
        ([(1, 10, 4)], [(5, 3, 4)]),
        ([(1, 10, 4)], [(5, 3, 3)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        m = rng.randint(0, 5)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 5)
            r = l + rng.randint(0, 5)
            w = rng.randint(1, 3)
            intervals.append((l, r, w))
        points = []
        for _ in range(m):
            p = rng.randint(0, 6)
            c = rng.randint(0, 5)
            cap = rng.randint(1, 5)
            points.append((p, c, cap))
        cases.append((intervals, points))
    return cases

def gen_large(rng):
    intervals1 = [(1, 1000, 1) for _ in range(300)]
    points1 = [(500, 7, 10000) for _ in range(300)]

    intervals2 = [(5, 50, 3) for _ in range(300)]
    points2 = [(10, 2, 2), (20, 5, 10), (30, 1, 1)]
    for p in range(1, 301):
        if p not in (10, 20, 30):
            points2.append((p, 100, 1))
    points2 = points2[:300]

    intervals3 = [(1, 100, 1) for _ in range(300)]
    points3 = [(1, 100, 1), (50, 1, 1000), (100, 100, 1)]
    for p in range(1, 301):
        if p not in (1, 50, 100):
            points3.append((p, 100, 1))
    points3 = points3[:300]

    return [(intervals1, points1), (intervals2, points2), (intervals3, points3)]
