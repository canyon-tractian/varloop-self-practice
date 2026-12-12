import bisect
import random

SPEC = '''
convex_budget_covering_interval(points, wedges, budget)

Points are integer x-coordinates of points inside a convex polygon. Wedges are disjoint integer intervals [left, right], given sorted by left edge. A cover is an interval whose endpoints are points from `points`; its cost is right_endpoint - left_endpoint. A cover covers a wedge when the wedge is contained in the cover.

Select covers so that every wedge is covered. Minimize the sum of cover costs. Return the minimum total cost if it is at most `budget`; otherwise return -1.

Input limits: 0 <= len(points) <= 400, 0 <= len(wedges) <= 250, coordinates are integers in [-10^9, 10^9], and budget is a nonnegative integer. The solution must handle the largest inputs in about one second.

Worked example:
points = [0, 10]
wedges = [(2, 4), (6, 8)]
budget = 10
returns 10, because one cover [0, 10] covers both wedges with cost 10.
With budget = 9 it returns -1.
'''

ENTRY = "convex_budget_covering_interval"


def brute(points, wedges, budget):
    pts = sorted(points)
    ws = sorted(wedges, key=lambda w: (w[0], w[1]))

    def cover_cost(i, j):
        left = bisect.bisect_right(pts, ws[i][0]) - 1
        if left < 0:
            return None
        right = bisect.bisect_left(pts, ws[j][1])
        if right >= len(pts):
            return None
        return pts[right] - pts[left]

    best = None

    def rec(start, cost):
        nonlocal best
        if start == len(ws):
            if best is None or cost < best:
                best = cost
            return
        for j in range(start, len(ws)):
            c = cover_cost(start, j)
            if c is None:
                continue
            rec(j + 1, cost + c)

    rec(0, 0)
    if best is None:
        return -1
    if best <= budget:
        return best
    return -1


def gen_small(rng):
    cases = [
        ([], [], 0),
        ([5], [], 10),
        ([0, 10], [(2, 4)], 100),
        ([0, 10], [(2, 4)], 5),
        ([0, 10], [(2, 4), (6, 8)], 100),
        ([0, 10], [(2, 4), (6, 8)], 9),
        ([0, 5, 10], [(2, 4), (6, 8)], 100),
        ([0, 5, 10], [(5, 5)], 0),
        ([-100, 100], [(-50, 50)], 0),
        ([-100, 100], [(-50, 50)], 150),
        ([0, 3, 6, 9], [(1, 2), (4, 5), (7, 8)], 20),
        ([0, 3, 6, 9], [(1, 2), (4, 5), (7, 8)], 8),
        ([0, 10], [(0, 10)], 10),
        ([0, 10], [(0, 10)], 9),
        ([0, 10], [(0, 10), (20, 30)], 100),
        ([0, 10, 20, 30], [(0, 10), (20, 30)], 40),
        ([0, 10, 20, 30], [(0, 10), (20, 30)], 39),
        ([1, 2, 3], [(1, 3)], 2),
        ([1, 2, 3], [(1, 3)], 1),
        ([0, 100], [(10, 20), (30, 40), (50, 60)], 100),
        ([0, 100], [(10, 20), (30, 40), (50, 60)], 99),
        ([0, 50, 100], [(10, 20), (30, 40), (60, 70)], 100),
        ([0, 50, 100], [(10, 20), (30, 40), (60, 70)], 99),
        ([0, 10], [(2, 4), (5, 6), (7, 8)], 10),
        ([0, 10], [(2, 4), (5, 6), (7, 8)], 9),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 5)
        pts = sorted(rng.sample(range(-20, 21), n)) if n else []
        ws = []
        for _ in range(rng.randint(0, 4)):
            l = rng.randint(-20, 10)
            r = l + rng.randint(0, 5)
            if r > 20:
                continue
            if all(r < w[0] or l > w[1] for w in ws):
                ws.append((l, r))
        ws.sort(key=lambda w: w[0])
        budget = rng.randint(0, 60)
        cases.append((pts, ws, budget))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 400
        pts = sorted([0, 10000] + list(rng.sample(range(1, 10000), n - 2)))
        m = 250
        ws = []
        for i in range(m):
            l = i * 40 + rng.randint(0, 5)
            r = l + rng.randint(5, 15)
            ws.append((l, r))
        cases.append((pts, ws, 10 ** 9))
    return cases
