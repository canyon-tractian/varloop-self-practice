import random

SPEC = '''
weighted_interval_stabbing_with_wrap_budget(C, points, intervals)

You are given a circular track of integer circumference C (2 <= C <= 1000000). Query points are distinct integer positions 0..C-1. Candidate intervals are arcs on the circle, given as (l, r, w): the clockwise arc from l to r, inclusive, with length ((r - l) mod C) + 1. If l > r the arc wraps across the C-1/0 boundary; otherwise it does not. A candidate is wrapping iff l > r. If l == r, the arc contains only position l.

Choose a subset S of candidates such that at most one candidate in S is wrapping and the union of the chosen arcs contains every query point. Minimize the sum of candidate weights. Return the minimum total weight as an int, or -1 if no such subset exists.

Rules: points are distinct; weights are nonnegative integers; intervals may be arbitrary. The solution must handle n <= 300 query points, m <= 1000 candidates, C <= 1000000, and weights <= 1000000 in about one second.

Worked example: C=10, points=[1,2,8], intervals=[(0,2,5),(7,9,3),(8,1,4)]. The minimum is 8: choose (0,2,5) and (7,9,3). Return 8.
'''

ENTRY = "weighted_interval_stabbing_with_wrap_budget"

def brute(C, points, intervals):
    best = None
    m = len(intervals)
    for mask in range(1, 1 << m):
        chosen = []
        wrap = 0
        total = 0
        for i in range(m):
            if (mask >> i) & 1:
                l, r, w = intervals[i]
                chosen.append((l, r, w))
                if l > r:
                    wrap += 1
                total += w
        if wrap > 1:
            continue
        covered = set()
        for l, r, w in chosen:
            if l <= r:
                positions = range(l, r + 1)
            else:
                positions = list(range(l, C)) + list(range(0, r + 1))
            for p in positions:
                covered.add(p)
        if all(p in covered for p in points):
            if best is None or total < best:
                best = total
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        (2, [], []),
        (2, [0], []),
        (2, [0], [(0, 0, 5)]),
        (2, [0, 1], [(0, 1, 7)]),
        (5, [4], [(4, 0, 9)]),
        (10, [1, 2], [(0, 2, 5), (1, 2, 5)]),
        (5, [0], [(0, 0, 0)]),
        (1000000, [0], [(0, 0, 3)]),
        (10, [1, 2, 8], [(0, 2, 5), (7, 9, 3), (8, 1, 4)]),
        (10, [0, 5, 9], [(0, 5, 10), (5, 9, 7), (9, 0, 6)]),
        (3, [0, 1, 2], [(0, 2, 4)]),
        (3, [0, 1, 2], [(0, 1, 4), (1, 2, 5)]),
        (4, [0, 3], [(0, 3, 2)]),
        (4, [0, 3], [(0, 2, 2), (1, 3, 3)]),
        (6, [2, 5], [(2, 5, 8)]),
        (6, [2, 5], [(5, 2, 1)]),
        (7, [0, 6], [(6, 0, 3)]),
        (8, [3, 4], [(3, 4, 6)]),
        (8, [3, 4], [(4, 3, 6)]),
        (9, [0, 8], [(0, 8, 10)]),
        (9, [0, 8], [(8, 0, 10)]),
        (10, [0, 9], [(0, 9, 1), (9, 0, 100)]),
        (11, [5], [(5, 5, 2), (0, 10, 100)]),
        (12, [0, 11], [(0, 11, 9)]),
        (12, [0, 11], [(11, 0, 9)]),
    ]
    for _ in range(10):
        C = rng.randint(2, 12)
        n = rng.randint(0, 5)
        points = rng.sample(range(C), n)
        m = rng.randint(0, 8)
        intervals = []
        for _ in range(m):
            l = rng.randint(0, C - 1)
            r = rng.randint(0, C - 1)
            w = rng.randint(0, 20)
            intervals.append((l, r, w))
        cases.append((C, points, intervals))
    return cases

def gen_large(rng):
    out = []
    for _ in range(3):
        C = 1000000
        points = list(range(0, 300))
        intervals = []
        for start in range(0, 300, 10):
            end = min(start + 25, 299)
            intervals.append((start, end, rng.randint(1, 1000000)))
        while len(intervals) < 1000:
            l = rng.randint(0, C - 1)
            r = rng.randint(0, C - 1)
            w = rng.randint(1, 1000000)
            intervals.append((l, r, w))
        out.append((C, points, intervals))
    return out
