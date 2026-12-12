import random
import itertools

SPEC = '''
interval_demand_min_cover(intervals, demands)

You are given weighted intervals and integer demands at integer points.
- intervals is a list of (start, end, weight), where start <= end are integers and weight is a positive integer.
- demands is a list of (point, demand), where point is an integer and demand is a positive integer.
- An interval covers a point p iff start <= p <= end.
- Choose a subset of intervals minimizing the sum of their weights so that, for every demanded point p with demand d, at least d chosen intervals cover p.
- Return the minimum total weight as an int. Return -1 if no subset can satisfy all demands.

Input size limits: at most 2000 intervals, at most 2000 demands, demand values between 1 and 5, weights between 1 and 1000000, and coordinates between 1 and 1000000000. A correct solution must handle the largest inputs in about one second.

Worked example:
intervals = [(1, 5, 10), (2, 4, 3), (4, 7, 8)]
demands = [(2, 1), (5, 1)]
The minimum is 10: choose interval (1, 5, 10), which covers both demanded points.
'''

ENTRY = "interval_demand_min_cover"

def brute(intervals, demands):
    n = len(intervals)
    best = None
    for size in range(0, n + 1):
        for idxs in itertools.combinations(range(n), size):
            total = sum(intervals[i][2] for i in idxs)
            if best is not None and total >= best:
                continue
            ok = True
            for p, d in demands:
                cnt = 0
                for i in idxs:
                    l, r, _ = intervals[i]
                    if l <= p <= r:
                        cnt += 1
                if cnt < d:
                    ok = False
                    break
            if ok and (best is None or total < best):
                best = total
    return -1 if best is None else best

def gen_small(rng):
    return [
        ([], []),
        ([], [(5, 1)]),
        ([(1, 10, 5)], []),
        ([(1, 10, 5)], [(5, 1)]),
        ([(1, 10, 5)], [(20, 1)]),
        ([(1, 10, 5), (1, 10, 7)], [(5, 1)]),
        ([(1, 10, 5), (1, 10, 5)], [(5, 1)]),
        ([(1, 10, 5), (1, 10, 5)], [(5, 2)]),
        ([(1, 10, 5), (1, 10, 5)], [(5, 3)]),
        ([(1, 5, 10), (2, 4, 3), (4, 7, 8)], [(2, 1), (5, 1)]),
        ([(1, 5, 10), (2, 4, 3), (4, 7, 8)], [(2, 1), (5, 1), (6, 1)]),
        ([(1, 100, 1)], [(50, 1)]),
        ([(1, 100, 100)], [(50, 1)]),
        ([(1, 100, 100), (40, 60, 1)], [(50, 1)]),
        ([(1, 100, 100), (40, 60, 1)], [(20, 1), (80, 1)]),
        ([(1, 10, 1), (11, 20, 1)], [(5, 1), (15, 1)]),
        ([(1, 10, 1), (11, 20, 1)], [(5, 1), (15, 2)]),
        ([(1, 10, 1), (1, 10, 1), (11, 20, 1)], [(5, 2), (15, 1)]),
        ([(1, 10, 1), (1, 10, 1), (11, 20, 1)], [(5, 2), (15, 2)]),
        ([(1, 10, 2), (1, 10, 2)], [(5, 2)]),
        ([(1, 10, 2), (1, 10, 2)], [(5, 3)]),
        ([(1, 10, 1), (5, 15, 1)], [(5, 1), (10, 1)]),
        ([(1, 10, 3), (1, 10, 2), (1, 10, 4)], [(5, 1)]),
        ([(1, 10, 3), (1, 10, 2), (1, 10, 4)], [(5, 2)]),
        ([(1, 10, 3), (1, 10, 2), (1, 10, 4)], [(5, 3)]),
        ([(1, 10, 1), (2, 9, 1), (3, 8, 1)], [(5, 3)]),
        ([(1, 10, 1), (2, 9, 1), (3, 8, 1)], [(5, 4)]),
        ([(1, 10, 7), (1, 10, 7)], [(5, 2)]),
        ([(1, 10, 7), (1, 10, 7)], [(5, 3)]),
        ([(1, 10, 1)], [(1, 5), (10, 5)]),
    ]

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 2000
        demands = [(p, rng.choice([1, 1, 1, 2])) for p in range(1, n + 1)]
        intervals = []
        for _ in range(n):
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            w = rng.randint(1, 1000)
            intervals.append((l, r, w))
        intervals.append((1, n, 1))
        out.append((intervals, demands))
    return out
