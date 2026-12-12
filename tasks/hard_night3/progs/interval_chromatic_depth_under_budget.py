import itertools

SPEC = '''
interval_chromatic_depth_under_budget(intervals, K, B)

You are given n weighted intervals and K available colors. Each interval is a tuple (start, end, weight), where start < end, start and end are integers, and weight is a positive integer.

Choose a color in {1, ..., K} for every interval. For a point p, the weighted depth of color c at p is the sum of the weights of all intervals of color c that contain p (intervals are closed). The assignment is valid iff, for every color c, the weighted depth of color c at every point is at most B.

Return the lexicographically smallest list of color labels, in input order, among all valid assignments. Return None if no valid assignment exists.

Input size limits: n <= 300, K <= 4, weights <= 100, B <= 10000, coordinates are integers. The largest instances must be solvable in about a second.

Worked example:
intervals = [(0, 10, 2), (5, 15, 3), (7, 8, 1)]
K = 2
B = 4
The lexicographically smallest valid assignment is [1, 2, 1]: interval 0 and interval 2 may share color 1 (weight 3 at their common overlap), while interval 1 cannot join color 1 because 2 + 3 = 5 > 4, so it gets color 2.
'''

ENTRY = "interval_chromatic_depth_under_budget"

def brute(intervals, K, B):
    n = len(intervals)
    if n == 0:
        return []
    points = sorted({p for iv in intervals for p in (iv[0], iv[1])})
    best = None
    for assignment in itertools.product(range(1, K + 1), repeat=n):
        ok = True
        for p in points:
            depths = {}
            for iv, c in zip(intervals, assignment):
                l, r, w = iv
                if l <= p <= r:
                    depths[c] = depths.get(c, 0) + w
            for c, d in depths.items():
                if d > B:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            cand = list(assignment)
            if best is None or cand < best:
                best = cand
    return best

def gen_small(rng):
    return [
        ([], 2, 1),
        ([(0, 1, 1)], 1, 1),
        ([(0, 1, 1)], 1, 0),
        ([(0, 1, 5)], 1, 5),
        ([(0, 1, 6)], 1, 5),
        ([(0, 10, 1), (5, 15, 1)], 2, 1),
        ([(0, 10, 1), (5, 15, 1)], 2, 2),
        ([(0, 10, 1), (5, 15, 1), (7, 8, 1)], 2, 2),
        ([(0, 10, 1), (0, 10, 1)], 2, 2),
        ([(0, 10, 1), (0, 10, 1)], 2, 1),
        ([(0, 10, 3), (0, 10, 4)], 2, 5),
        ([(0, 10, 3), (0, 10, 4)], 2, 7),
        ([(0, 10, 2), (0, 10, 2), (0, 10, 2)], 2, 4),
        ([(0, 10, 1), (0, 10, 1)], 1, 1),
        ([(0, 10, 1), (0, 10, 1)], 1, 2),
        ([(0, 1, 1), (2, 3, 1)], 1, 1),
        ([(0, 10, 1), (2, 3, 1)], 1, 2),
        ([(0, 10, 1), (2, 3, 1)], 1, 1),
        ([(0, 10, 100)], 1, 100),
        ([(0, 10, 100)], 1, 99),
        ([(0, 10, 1), (0, 10, 1), (0, 10, 1)], 2, 2),
        ([(0, 10, 1), (0, 10, 1), (0, 10, 1), (0, 10, 1)], 2, 2),
        ([(0, 10, 1), (0, 10, 1), (0, 10, 1), (0, 10, 1), (0, 10, 1)], 2, 2),
        ([(0, 10, 1), (0, 10, 1), (0, 10, 1), (0, 10, 1), (0, 10, 1)], 3, 2),
        ([(0, 10, 1), (0, 10, 1), (0, 10, 1), (0, 10, 1), (0, 10, 1), (0, 10, 1)], 3, 2),
        ([(0, 10, 1), (0, 10, 1), (0, 10, 1), (0, 10, 1), (0, 10, 1), (0, 10, 1), (0, 10, 1)], 3, 2),
        ([(0, 10, 1), (0, 10, 1), (0, 10, 1), (0, 10, 1), (0, 10, 1), (0, 10, 1), (0, 10, 1)], 3, 3),
        ([(0, 10, 1), (0, 5, 1)], 2, 1),
        ([(0, 10, 1), (0, 5, 1)], 2, 2),
        ([(0, 10, 2), (5, 15, 3)], 2, 3),
    ]

def gen_large(rng):
    return [
        ([(0, 10, 1) for _ in range(300)], 3, 100),
        ([(0, 10, 1) for _ in range(250)], 4, 80),
        ([(0, 10, 1) for _ in range(200)], 2, 120),
    ]
