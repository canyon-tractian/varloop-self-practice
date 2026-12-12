import itertools

SPEC = '''
cutoff_interval_stabbing_with_weights(intervals, k)

intervals is a list of n triples (l, r, w), where l and r are integers with 0 <= l <= r <= 10**9, and w is an integer weight with 0 <= w <= 10**9. k is an integer with 0 <= k <= n.

A point p (an integer) stabs an interval (l, r, w) iff l <= p <= r. Choose exactly k integer points. Repetitions are allowed but never help. Return the minimum possible sum of w over all intervals that are not stabbed by any chosen point.

Input size limits: n up to 2000, k up to n, weights up to 10**9. The solution must handle the largest sizes in about one second.

Worked example:
intervals = [(1, 4, 10), (2, 3, 5), (5, 7, 20)]
k = 1
Choosing p = 5 stabs only the third interval, leaving weight 10 + 5 = 15. Choosing p = 2 leaves weight 20. The minimum unstabbed weight is 15.
'''

ENTRY = "cutoff_interval_stabbing_with_weights"


def brute(intervals, k):
    n = len(intervals)
    if k <= 0:
        return sum(w for _, _, w in intervals)
    if k >= n:
        return 0
    if n == 0:
        return 0
    lo = min(l for l, _, _ in intervals)
    hi = max(r for _, r, _ in intervals)
    pts = list(range(lo, hi + 1))
    if k > len(pts):
        return 0
    best = sum(w for _, _, w in intervals)
    for combo in itertools.combinations(pts, k):
        stabbed = [False] * n
        for p in combo:
            for i, (l, r, w) in enumerate(intervals):
                if l <= p <= r:
                    stabbed[i] = True
        total = sum(w for (_, _, w), s in zip(intervals, stabbed) if not s)
        if total < best:
            best = total
    return best


def gen_small(rng):
    cases = [
        ([], 0),
        ([(2, 2, 7)], 0),
        ([(2, 2, 7)], 1),
        ([(0, 4, 0)], 1),
        ([(1, 3, 5), (2, 4, 5)], 1),
        ([(1, 3, 5), (2, 4, 5)], 2),
        ([(0, 1, 9), (2, 3, 9), (4, 5, 9)], 1),
        ([(0, 5, 1), (1, 2, 100), (3, 4, 100)], 2),
        ([(0, 2, 3), (2, 4, 4), (4, 6, 5)], 3),
        ([(0, 6, 1), (1, 5, 2), (2, 4, 3), (3, 3, 4)], 2),
    ]
    while len(cases) < 25:
        n = rng.randint(1, 5)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 3)
            r = l + rng.randint(0, 2)
            w = rng.choice([0, 1, 5, 10, 100])
            intervals.append((l, r, w))
        k = rng.randint(0, n)
        cases.append((intervals, k))
    return cases


def gen_large(rng):
    cases = []
    for k in (1000, 1500, 2000):
        n = 2000
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 1_000_000_000)
            r = l + rng.randint(0, 50)
            w = rng.randint(0, 1_000_000_000)
            intervals.append((l, r, w))
        cases.append((intervals, k))
    return cases
