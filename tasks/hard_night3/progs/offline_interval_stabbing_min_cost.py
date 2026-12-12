import itertools

SPEC = '''
offline_interval_stabbing_min_cost(intervals, points)

You are given a list of intervals and a list of query points. Each interval is a list
[left, right, weight] with left <= right and weight a positive integer. A chosen interval
covers a point p exactly when left <= p <= right.

Choose a minimum-weight subset of the given intervals such that every point in `points`
is covered by at least one chosen interval. Return the minimum total weight of such a
subset. If some point cannot be covered by any interval, return -1. If `points` is empty,
return 0. Duplicate intervals are allowed.

Input limits: 0 <= len(intervals) <= 250000, 0 <= len(points) <= 200000,
0 <= left <= right <= 10**9, 0 <= p <= 10**9, and 1 <= weight <= 10**9.
The solution must handle the largest inputs in about one second.

Worked example:
intervals = [[1, 10, 5], [5, 15, 3], [20, 30, 1]]
points = [3, 12]

Point 3 is covered only by interval 0, and point 12 is covered only by interval 1.
Interval 2 covers no point. The minimum total weight is 5 + 3 = 8.
Return 8.
'''

ENTRY = "offline_interval_stabbing_min_cost"

def brute(intervals, points):
    if not points:
        return 0
    n = len(intervals)
    if n == 0:
        return -1

    def covers(idxs):
        for p in points:
            ok = False
            for i in idxs:
                l, r, w = intervals[i]
                if l <= p <= r:
                    ok = True
                    break
            if not ok:
                return False
        return True

    best = None
    for size in range(0, n + 1):
        for idxs in itertools.combinations(range(n), size):
            total = sum(intervals[i][2] for i in idxs)
            if best is not None and total >= best:
                continue
            if covers(idxs):
                best = total
                break
        if best is not None:
            break
    return best if best is not None else -1

def gen_small(rng):
    tuples = [
        ([], []),
        ([], [5]),
        ([[1, 10, 3]], [5]),
        ([[1, 10, 3]], [20]),
        ([[1, 10, 5], [1, 10, 2]], [5]),
        ([[1, 10, 4], [1, 10, 4]], [5]),
        ([[1, 10, 1], [5, 15, 1]], [7]),
        ([[1, 10, 2], [5, 15, 2]], [3, 12]),
        ([[1, 10, 1], [5, 15, 1]], [3, 12]),
        ([[1, 10, 1], [5, 15, 1]], [3, 12, 7]),
        ([[1, 10, 7]], [1]),
        ([[1, 10, 7]], [10]),
        ([[1, 10, 7]], [11]),
        ([[10**9, 10**9 + 5, 9]], [10**9 + 2]),
        ([[0, 100, 10**9]], [50]),
        ([[0, 10, 5], [0, 10, 5], [0, 10, 5]], [5]),
        ([[0, 1, 1], [10, 11, 1]], [0, 10]),
        ([[0, 10, 3]], [5, 5, 5]),
        ([[0, 1, 1], [100, 101, 1]], [50]),
        ([[0, 100, 8]], [1, 50, 99]),
        ([[0, 50, 2], [50, 100, 2]], [0, 50, 100]),
        ([[0, 10, 3], [5, 15, 3]], [2, 12]),
        ([[0, 10, 1], [0, 10, 100]], [5]),
        ([[0, 10, 1], [0, 10, 1], [0, 10, 1]], [5]),
        ([[0, 10, 2], [5, 15, 2]], [4, 14]),
        ([[0, 10, 1], [0, 10, 2], [0, 10, 3]], [5]),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        m = rng.randint(0, 6)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 20)
            r = l + rng.randint(0, 10)
            intervals.append([l, r, rng.randint(1, 5)])
        points = [rng.randint(0, 30) for _ in range(m)]
        tuples.append((intervals, points))
    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        m = 200000
        points = [rng.randint(0, 10**9) for _ in range(m)]
        intervals = [[p, p, 1] for p in points]
        for _ in range(50000):
            l = rng.randint(0, 10**9 - 50000)
            r = l + rng.randint(1000, 50000)
            intervals.append([l, r, rng.randint(1, 1000)])
        out.append((intervals, points))
    return out
