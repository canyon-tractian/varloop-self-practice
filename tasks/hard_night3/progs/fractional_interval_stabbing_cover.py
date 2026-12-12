import random
import itertools

SPEC = '''
fractional_interval_stabbing_cover(intervals)

You are given a list `intervals` of closed integer intervals `[left, right]`, where `left <= right`. A fractional point set assigns a nonnegative weight to points on the real line. A point with weight at least 1 stabbed an interval if it lies in that interval. The total weight of a point set is the sum of its point weights.

Return the minimum total weight of a fractional point set such that every input interval is stabbed by at least one point of weight at least 1.

Rules:
- `intervals` may be empty; return 0.
- Each interval is a list or tuple of two integers `[left, right]`, with `0 <= left <= right <= 1000000000`.
- There are at most 2000 intervals.
- The answer is an integer between 0 and 2000.
- The solution must handle the largest inputs in about one second.

Worked example:
intervals = [[1, 5], [2, 3], [4, 6]]
return 2
'''

ENTRY = "fractional_interval_stabbing_cover"

def brute(intervals):
    pts = sorted({x for iv in intervals for x in (iv[0], iv[1])})
    if not intervals:
        return 0
    for k in range(1, len(pts) + 1):
        for combo in itertools.combinations(pts, k):
            ok = True
            for l, r in intervals:
                if not any(l <= p <= r for p in combo):
                    ok = False
                    break
            if ok:
                return k
    return 0

def gen_small(rng):
    cases = [
        [],
        [[5, 5]],
        [[3, 7]],
        [[1, 2], [1, 2]],
        [[1, 2], [3, 4]],
        [[1, 2], [2, 3]],
        [[1, 10], [2, 3], [4, 5]],
        [[1, 4], [2, 3], [3, 5]],
        [[0, 1000000000], [0, 1000000000]],
        [[2, 2], [2, 2], [2, 2]],
        [[1, 3], [2, 4], [3, 5]],
        [[5, 5], [5, 5], [5, 5]],
        [[1, 6], [2, 3], [4, 5], [2, 5]],
        [[1, 2], [2, 3], [3, 4], [4, 5]],
        [[1, 4], [2, 3], [3, 4]],
        [[0, 0], [0, 0]],
        [[7, 7], [7, 8], [6, 7]],
        [[1, 1], [1, 2], [2, 2]],
        [[10, 20], [10, 20], [10, 20]],
        [[1, 100], [50, 60], [90, 100]],
    ]
    while len(cases) < 25:
        n = rng.randint(0, 5)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 5)
            r = rng.randint(l, 5)
            intervals.append([l, r])
        cases.append(intervals)
    return [(intervals,) for intervals in cases[:25]]

def gen_large(rng):
    cases = []
    for _ in range(3):
        intervals = []
        for _ in range(2000):
            l = rng.randint(0, 999000000)
            r = l + rng.randint(0, 1000)
            intervals.append([l, r])
        cases.append((intervals,))
    return cases
