import random
import itertools

SPEC = '''
minimum_weighted_stabbing_set_on_interval_graph(intervals, points)

You are given n weighted intervals on a line and m demanded points on the same line.
Each interval is a tuple (left, right, weight) with left <= right and weight a positive integer.
The points list is sorted increasingly and contains distinct integers.
An interval stabs a point when left <= point <= right.
A stabbing set is a set of interval indices whose intervals cover every demanded point.
Choose a stabbing set of minimum total weight.

Return the minimum total weight as an integer, or None if no set of intervals can cover all demanded points.
If points is empty, return 0.

Input size limits: n <= 1500, m <= 1500, coordinates and weights are integers, weights are positive.
The solution must handle the largest inputs in about one second.

Worked example:
intervals = [(1, 10, 5), (5, 20, 3), (8, 15, 4)]
points = [2, 7, 12]
The minimum is 8: use interval 0 to cover points 2 and 7, and interval 1 to cover points 7 and 12.
'''

ENTRY = "minimum_weighted_stabbing_set_on_interval_graph"


def brute(intervals, points):
    n = len(intervals)
    best = None
    for size in range(0, n + 1):
        for idxs in itertools.combinations(range(n), size):
            total = 0
            ok = True
            for p in points:
                covered = False
                for i in idxs:
                    l, r, w = intervals[i]
                    if l <= p <= r:
                        covered = True
                        break
                if not covered:
                    ok = False
                    break
            if ok:
                total = sum(intervals[i][2] for i in idxs)
                if best is None or total < best:
                    best = total
                break
    return best


def gen_small(rng):
    tuples = [
        ([], []),
        ([], [1]),
        ([(1, 10, 5)], []),
        ([(1, 10, 5)], [5]),
        ([(1, 10, 5)], [20]),
        ([(1, 10, 5)], [1, 10]),
        ([(1, 10, 5), (1, 10, 7)], [5]),
        ([(1, 10, 5), (1, 10, 5)], [5]),
        ([(1, 5, 4), (6, 10, 4)], [5, 6]),
        ([(1, 10, 9), (1, 5, 1), (6, 10, 1)], [5, 6]),
        ([(1, 10, 1), (1, 10, 100)], [5]),
        ([(2, 8, 3)], [2, 8]),
        ([(2, 8, 3)], [1, 9]),
        ([(1, 3, 2), (2, 4, 2), (3, 5, 2)], [1, 4, 5]),
        ([(1, 100, 10), (1, 100, 1)], [50]),
        ([(1, 2, 1), (2, 3, 1), (3, 4, 1)], [2]),
        ([(1, 4, 1), (2, 3, 100)], [2, 3]),
        ([(1, 10, 2), (1, 10, 2), (1, 10, 2)], [5]),
    ]
    for _ in range(14):
        m = rng.randint(0, 5)
        points = sorted(rng.sample(range(0, 6), m))
        n = rng.randint(0, 6)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 5)
            r = rng.randint(l, 5)
            w = rng.randint(1, 4)
            intervals.append((l, r, w))
        tuples.append((intervals, points))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        m = 1500
        points = list(range(1, m + 1))
        intervals = [(1, m, 1)]
        for _ in range(m - 1):
            l = rng.randint(1, m)
            r = rng.randint(l, m)
            w = rng.randint(1, 100)
            intervals.append((l, r, w))
        tuples.append((intervals, points))
    return tuples
