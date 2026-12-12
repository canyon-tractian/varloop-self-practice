import math
import bisect

SPEC = '''
offline_gcd_dominance_count_batch(points, thresholds)

points is a list of [x, y] integer pairs. thresholds is a list of nonnegative integers.
For each point p_i = (x_i, y_i), consider every point p_j = (x_j, y_j) such that
x_j <= x_i and y_j <= y_i (including j = i). Let g_i be the minimum gcd(x_j, y_j)
over those dominating points. For each threshold k, count the number of indices i
such that g_i <= k. Return a list of integers, one count per threshold, in the same
order as thresholds.

Limits: 0 <= len(points) <= 100000, 0 <= len(thresholds) <= 100000,
1 <= x_i, y_i <= 300, 0 <= k <= 300. The solution must handle the largest sizes in about a second.

Worked example:
points = [[2, 4], [4, 2], [2, 2]]
thresholds = [1, 2, 4]
g_i = [2, 2, 2], so the return value is [0, 3, 3].
'''

ENTRY = "offline_gcd_dominance_count_batch"

def brute(points, thresholds):
    n = len(points)
    gs = []
    for i in range(n):
        xi, yi = points[i]
        best = None
        for j in range(n):
            xj, yj = points[j]
            if xj <= xi and yj <= yi:
                g = math.gcd(xj, yj)
                if best is None or g < best:
                    best = g
        gs.append(best)
    gs.sort()
    return [bisect.bisect_right(gs, k) for k in thresholds]

def gen_small(rng):
    cases = [
        ([], []),
        ([], [1, 5]),
        ([[1, 1]], []),
        ([[1, 1]], [1]),
        ([[1, 1]], [0]),
        ([[2, 4]], [1, 2, 4]),
        ([[2, 4]], [3]),
        ([[6, 9]], [3, 6]),
        ([[6, 9]], [2]),
        ([[2, 2], [4, 4]], [2, 4]),
        ([[4, 4], [2, 2]], [2, 4]),
        ([[2, 4], [4, 2]], [2]),
        ([[2, 4], [2, 2]], [2]),
        ([[2, 2], [2, 4]], [2]),
        ([[3, 6], [6, 3], [3, 3]], [3]),
        ([[5, 10], [10, 5]], [5]),
        ([[1, 2], [2, 1], [2, 2]], [1, 2]),
        ([[4, 6], [6, 4]], [2, 3]),
        ([[8, 12]], [4]),
        ([[2, 2], [2, 2], [2, 2]], [2]),
        ([[2, 6], [4, 2], [6, 3]], [2, 3, 6]),
        ([[3, 9], [9, 3], [3, 3]], [3, 9]),
    ]
    for _ in range(12):
        n = rng.randint(0, 5)
        points = [[rng.randint(1, 4), rng.randint(1, 4)] for _ in range(n)]
        m = rng.randint(0, 4)
        thresholds = [rng.randint(0, 4) for _ in range(m)]
        cases.append((points, thresholds))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        points = [[rng.randint(1, 300), rng.randint(1, 300)] for _ in range(100000)]
        thresholds = [rng.randint(1, 300) for _ in range(100000)]
        cases.append((points, thresholds))
    return cases
