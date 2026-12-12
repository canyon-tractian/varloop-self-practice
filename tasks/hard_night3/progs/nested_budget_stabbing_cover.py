import random
import itertools

SPEC = '''
nested_budget_stabbing_cover(points, intervals, budget)

points is a list of (position, weight) tuples. positions are distinct integers.
intervals is a list of (left, right, weight, xor_label) tuples. An interval stabs a
point (p, w) iff left <= p <= right.
Choose a subset of intervals so that every point is stabbed by at least one chosen
interval. The total xor_label of chosen intervals must be at most budget.
Return the minimum possible sum of chosen interval weights, or None if no subset
can stab every point within budget.

Input limits: 0 <= len(points) <= 2000, 0 <= len(intervals) <= 5000,
positions are integers in [1, 2000], weights are integers in [1, 100],
xor_label are integers in [0, 10], budget is an integer in [0, 10**18].
If budget is smaller than the sum of all xor_label values, then budget <= 25.
The solution must handle the largest sizes in about one second.

Worked example:
points = [(1, 10), (2, 20)]
intervals = [(1, 2, 5, 3), (1, 1, 7, 1), (2, 2, 8, 1)]
budget = 10
The interval (1, 2, 5, 3) stabs both points and costs 5 with xor_label 3, so the
return value is 5.
'''

ENTRY = "nested_budget_stabbing_cover"


def brute(points, intervals, budget):
    n = len(intervals)
    best = None
    for size in range(0, n + 1):
        for idxs in itertools.combinations(range(n), size):
            total_xor = 0
            total_weight = 0
            ok = True
            for i in idxs:
                _, _, w, x = intervals[i]
                total_xor += x
                total_weight += w
                if total_xor > budget:
                    ok = False
                    break
            if not ok:
                continue
            chosen = [intervals[i] for i in idxs]
            if all(any(l <= p <= r for l, r, _, _ in chosen) for p, _ in points):
                if best is None or total_weight < best:
                    best = total_weight
        if best is not None:
            return best
    return None


def gen_small(rng):
    fixed = [
        ([], [], 0),
        ([(5, 3)], [], 10),
        ([(5, 3)], [(5, 5, 4, 0)], 0),
        ([(5, 3)], [(5, 5, 4, 1)], 0),
        ([(5, 3)], [(5, 5, 4, 1)], 1),
        ([(1, 1), (2, 1)], [(1, 2, 9, 2)], 2),
        ([(1, 1), (2, 1)], [(1, 1, 4, 1), (2, 2, 5, 1)], 2),
        ([(1, 1), (2, 1)], [(1, 1, 4, 1), (2, 2, 5, 1)], 1),
        ([(1, 1), (2, 1)], [(1, 2, 7, 1), (1, 2, 7, 1)], 2),
        ([(1, 100), (2, 100), (3, 100)], [(1, 3, 50, 0)], 0),
        ([(1, 1), (2, 1), (3, 1)], [(1, 2, 3, 5), (2, 3, 4, 5)], 9),
        ([(1, 1), (2, 1), (3, 1)], [(1, 2, 3, 5), (2, 3, 4, 5)], 10),
        ([(1, 1), (10, 1)], [(1, 10, 100, 0)], 0),
        ([(1, 1), (10, 1)], [(1, 5, 1, 0), (6, 10, 1, 0)], 0),
        ([(1, 1), (10, 1)], [(1, 5, 1, 0), (6, 10, 1, 0)], 0),
        ([(1, 1), (2, 1), (3, 1), (4, 1)], [(1, 4, 20, 3), (1, 2, 10, 1), (3, 4, 10, 1)], 2),
        ([(1, 1), (2, 1), (3, 1), (4, 1)], [(1, 4, 20, 3), (1, 2, 10, 1), (3, 4, 10, 1)], 3),
        ([(1, 1), (2, 1)], [(1, 2, 1, 100)], 99),
        ([(1, 1), (2, 1)], [(1, 2, 1, 100)], 100),
        ([(1, 1), (2, 1)], [(1, 2, 1, 100)], 101),
    ]
    out = list(fixed)
    while len(out) < 28:
        n = rng.randint(0, 4)
        points = [(i + 1, rng.randint(1, 20)) for i in range(n)]
        m = rng.randint(0, 6)
        intervals = []
        for _ in range(m):
            l = rng.randint(1, n + 1)
            r = rng.randint(l, n + 1)
            intervals.append((l, r, rng.randint(1, 30), rng.randint(0, 3)))
        budget = rng.randint(0, 5)
        out.append((points, intervals, budget))
    return out


def gen_large(rng):
    out = []
    for _ in range(3):
        n = 2000
        points = [(i + 1, rng.randint(1, 100)) for i in range(n)]
        intervals = [(1, n, rng.randint(500, 1000), 0)]
        for _ in range(4999):
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            intervals.append((l, r, rng.randint(1, 100), rng.randint(0, 10)))
        budget = sum(x for *_, x in intervals) + 10**9
        out.append((points, intervals, budget))
    return out
