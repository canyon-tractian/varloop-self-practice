import random

SPEC = '''
minimum_weight_cover_with_xor_parity_labels(intervals, points, target)

You are given weighted intervals and a set of required integer points. Each interval is a tuple
(left, right, weight, label), where left and right are integers with left <= right, weight is a
positive integer, and label is 0 or 1. The interval covers every integer x with left <= x <= right.
The points argument is a list of distinct integer coordinates that must be covered; its order does
not matter. The target argument is 0 or 1.

Choose a subset of the intervals, using each interval at most once, such that:
1. every point in points is covered by at least one chosen interval;
2. the bitwise XOR of the labels of the chosen intervals equals target.

Return the minimum possible total weight of a chosen subset. The XOR of an empty set of labels is 0.
If no subset satisfies the conditions, return None.

Input size limits: 0 <= len(intervals) <= 2500, 0 <= len(points) <= 2500, all coordinates are
integers between -10^9 and 10^9, weights are positive integers up to 10^18, and labels/target are
in {0, 1}. A solution must handle the largest allowed sizes in about a second.

Worked example:
intervals = [(1, 5, 10, 0), (1, 3, 4, 1), (4, 6, 6, 1), (2, 5, 7, 0)]
points = [1, 3, 5]
target = 1

The minimum-weight valid choice is intervals (1, 3, 4, 1) and (2, 5, 7, 0): they cover points 1, 3,
and 5, have total weight 4 + 7 = 11, and their labels XOR to 1 XOR 0 = 1. Return 11.
'''

ENTRY = "minimum_weight_cover_with_xor_parity_labels"


def brute(intervals, points, target):
    intervals = list(intervals)
    points = list(points)
    n = len(intervals)
    best = None
    for mask in range(0, 1 << n):
        chosen = [intervals[i] for i in range(n) if ((mask >> i) & 1)]
        ok = True
        for p in points:
            if not any(iv[0] <= p <= iv[1] for iv in chosen):
                ok = False
                break
        if not ok:
            continue
        total = 0
        lab = 0
        for iv in chosen:
            total += iv[2]
            lab ^= iv[3]
        if lab != target:
            continue
        if best is None or total < best:
            best = total
    return best


def gen_small(rng):
    cases = [
        ([], [], 0),
        ([], [], 1),
        ([], [1], 0),
        ([(1, 1, 5, 0)], [1], 0),
        ([(1, 1, 5, 0)], [1], 1),
        ([(1, 2, 3, 1)], [1, 2], 1),
        ([(1, 2, 3, 1)], [1, 2], 0),
        ([(1, 2, 3, 0), (1, 2, 4, 1)], [1], 1),
        ([(1, 2, 3, 0), (1, 2, 4, 1)], [1], 0),
        ([(1, 2, 5, 0), (1, 2, 5, 1)], [1], 1),
        ([(1, 2, 5, 1), (1, 2, 5, 1)], [1], 0),
        ([(1, 3, 2, 1), (2, 4, 2, 1)], [1, 4], 0),
        ([(1, 3, 2, 1), (2, 4, 2, 1)], [1, 4], 1),
        ([(1, 4, 1, 0), (1, 4, 2, 1)], [1, 4], 1),
        ([(1, 4, 1, 0), (1, 4, 2, 1)], [1, 4], 0),
        ([(1, 2, 1, 0), (2, 3, 1, 0), (1, 3, 10, 1)], [1, 3], 1),
        ([(1, 2, 1, 0), (2, 3, 1, 0), (1, 3, 10, 1)], [1, 3], 0),
        ([(1, 2, 1, 1), (2, 3, 1, 1)], [1, 3], 0),
        ([(1, 2, 1, 1), (2, 3, 1, 1)], [1, 3], 1),
        ([(1, 2, 1, 1), (2, 3, 1, 0)], [1, 3], 1),
        ([(1, 2, 1, 1), (2, 3, 1, 0)], [1, 3], 0),
        ([(1, 1, 100, 1), (1, 1, 1, 0)], [1], 0),
        ([(1, 1, 100, 1), (1, 1, 1, 0)], [1], 1),
        ([(1, 5, 3, 0), (1, 5, 3, 1)], [1, 5], 1),
        ([(1, 5, 3, 0), (1, 5, 3, 1)], [1, 5], 0),
    ]
    for _ in range(10):
        n = rng.randint(0, 4)
        m = rng.randint(0, 4)
        pts = sorted(rng.sample(range(1, 6), m))
        intervals = []
        for _ in range(n):
            l = rng.randint(1, 5)
            r = rng.randint(l, 5)
            w = rng.randint(1, 10)
            lab = rng.randint(0, 1)
            intervals.append((l, r, w, lab))
        cases.append((intervals, pts, rng.randint(0, 1)))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        m = 2500
        n = 2500
        points = list(range(1, m + 1))
        target = rng.randint(0, 1)
        intervals = [(1, m, 1, target)]
        for _ in range(n - 1):
            l = rng.randint(1, m)
            r = rng.randint(l, m)
            w = rng.randint(1, 10 ** 9)
            lab = rng.randint(0, 1)
            intervals.append((l, r, w, lab))
        cases.append((intervals, points, target))
    return cases
