import itertools

SPEC = '''
bounded_interval_stabbing_cover_min_weight(points, intervals)

points: list of integers, up to 2000 elements.
intervals: list of triples (l, r, w), up to 5000 elements.
  l and r are integers with l <= r.
  w is a positive integer weight, up to 10^9.
  An interval stabs a point p when l <= p <= r.
  The weight class of an interval is its weight w.

Choose a subset S of intervals such that:
  1. For every weight value w, at most one selected interval has weight w.
  2. The selected intervals stab every point in points.

Return the minimum possible sum of the weights of the selected intervals.
If no such subset exists, return None.
If points is empty, return 0.

Input limits: points up to 2000, intervals up to 5000, weights positive integers up to 10^9.
A solution must handle the largest sizes in about a second.

Worked example:
points = [1, 2, 3, 4]
intervals = [(1, 2, 5), (3, 4, 5), (2, 3, 7), (1, 4, 9)]
The two weight-5 intervals cannot both be selected. The minimum is achieved by selecting (1, 4, 9), so the return value is 9.
'''

ENTRY = "bounded_interval_stabbing_cover_min_weight"

def brute(points, intervals):
    pts = set(points)
    if not pts:
        return 0

    groups = {}
    for idx, (l, r, w) in enumerate(intervals):
        groups.setdefault(w, []).append(idx)

    choices = [[None] + idxs for idxs in groups.values()]
    best = None

    for combo in itertools.product(*choices):
        selected = [intervals[i] for i in combo if i is not None]
        if all(any(l <= p <= r for l, r, w in selected) for p in pts):
            total = sum(w for l, r, w in selected)
            if best is None or total < best:
                best = total

    return best

def gen_small(rng):
    tuples = [
        ([], []),
        ([], [(0, 10, 5)]),
        ([5], [(5, 5, 3)]),
        ([5], [(0, 4, 3)]),
        ([1, 2, 3], [(1, 3, 2)]),
        ([1, 2, 3], [(1, 2, 2), (2, 3, 2)]),
        ([1, 2, 3], [(1, 2, 2), (2, 3, 3)]),
        ([1, 2, 3], [(1, 2, 2), (2, 3, 2), (1, 3, 10)]),
        ([1, 2, 3, 4], [(1, 2, 1), (3, 4, 1), (2, 3, 1)]),
        ([0, 10], [(0, 10, 4)]),
        ([0, 10], [(0, 5, 4), (6, 10, 4)]),
        ([0, 10], [(0, 5, 4), (6, 10, 5)]),
        ([5, 5, 5], [(5, 5, 2)]),
        ([1, 2, 3], [(1, 2, 1), (2, 3, 1), (1, 3, 100)]),
        ([1, 2, 3], [(1, 2, 1), (2, 3, 1), (1, 3, 1)]),
        ([1, 2, 3], [(1, 3, 1), (1, 2, 2), (2, 3, 2)]),
        ([1, 2, 3], [(1, 2, 1), (2, 3, 2), (1, 3, 3)]),
        ([1, 2, 3, 4, 5], [(1, 5, 10)]),
        ([1, 2, 3, 4, 5], [(1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1)]),
        ([1, 2, 3, 4, 5], [(1, 2, 1), (3, 4, 1), (5, 5, 2)]),
        ([2, 4, 6], [(2, 6, 8)]),
        ([2, 4, 6], [(2, 4, 8), (4, 6, 8)]),
    ]

    while len(tuples) < 30:
        n = rng.randint(0, 5)
        points = [rng.randint(0, 6) for _ in range(n)]
        m = rng.randint(0, 5)
        intervals = []
        for _ in range(m):
            l = rng.randint(0, 6)
            r = rng.randint(l, 6)
            w = rng.randint(1, 3)
            intervals.append((l, r, w))
        tuples.append((points, intervals))

    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        points = list(range(1, 2001))
        intervals = [(1, 2000, 7)]
        for _ in range(4999):
            l = rng.randint(1, 1999)
            r = rng.randint(l, 1999)
            intervals.append((l, r, 1))
        out.append((points, intervals))
    return out
