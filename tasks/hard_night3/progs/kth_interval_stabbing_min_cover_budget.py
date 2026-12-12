import random

SPEC = '''
kth_interval_stabbing_min_cover_budget(intervals, k, budget)

You are given a list `intervals` of `n` integer intervals `[l, r]`, where `0 <= l <= r <= 10**9`.
You are also given `k`, where `k` is either `1` or `2`, and a nonnegative integer `budget`.

Only candidate points are allowed: every left endpoint `l` and every right endpoint `r` of every interval.
A candidate point `p` stabs an interval `[l, r]` exactly when `l <= p <= r`.
Choose a set of distinct candidate points so that the chosen points stab at least `k` intervals.

Return a list `[m, x]`, where:
- `m` is the minimum possible number of chosen points, and
- `x` is the minimum xor of the chosen points among all minimum-size choices.

If no minimum-size choice has xor `<= budget`, return `[-1, -1]`.

Input limits:
- `0 <= n <= 2000`
- `k in {1, 2}`
- `0 <= budget <= 2**62`
- endpoints are integers in `[0, 10**9]`

The solution must handle the largest sizes in about one second.

Worked example:
`intervals = [[1, 2], [3, 4], [5, 6]]`, `k = 2`, `budget = 100`.
No single candidate point stabs two intervals. Choose point `2` from `[1, 2]` and point `3` from `[3, 4]`; they stab two intervals and `2 ^ 3 = 1`.
Return `[2, 1]`.
'''

ENTRY = "kth_interval_stabbing_min_cover_budget"

def brute(intervals, k, budget):
    points = sorted({p for iv in intervals for p in (iv[0], iv[1])})

    def count_stabbed(p):
        return sum(1 for l, r in intervals if l <= p <= r)

    if k == 1:
        for p in points:
            if count_stabbed(p) >= 1 and p <= budget:
                return [1, p]
        return [-1, -1]

    # k == 2
    for p in points:
        if count_stabbed(p) >= 2 and p <= budget:
            return [1, p]

    best = None
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            p, q = points[i], points[j]
            stabbed = 0
            for l, r in intervals:
                if (l <= p <= r) or (l <= q <= r):
                    stabbed += 1
            if stabbed >= 2:
                x = p ^ q
                if x <= budget and (best is None or x < best):
                    best = x
    if best is None:
        return [-1, -1]
    return [2, best]

def gen_small(rng):
    return [
        ([], 1, 10),
        ([], 2, 10),
        ([[5, 5]], 1, 5),
        ([[5, 5]], 1, 4),
        ([[5, 5]], 2, 10),
        ([[1, 4], [2, 3]], 2, 10),
        ([[1, 4], [2, 3]], 2, 1),
        ([[1, 2], [3, 4]], 2, 100),
        ([[1, 2], [3, 4]], 2, 0),
        ([[1, 2], [3, 4]], 2, 1),
        ([[1, 2], [3, 4]], 2, 2),
        ([[1, 2], [3, 4]], 1, 0),
        ([[0, 0]], 1, 0),
        ([[0, 10], [5, 15]], 2, 7),
        ([[0, 10], [5, 15]], 2, 4),
        ([[1, 10], [2, 3], [4, 5]], 2, 100),
        ([[1, 10], [2, 3], [4, 5]], 2, 1),
        ([[1, 2], [1, 2]], 2, 100),
        ([[1, 2], [2, 3]], 2, 100),
        ([[1, 2], [2, 3]], 2, 1),
        ([[0, 1], [2, 3], [4, 5]], 2, 7),
        ([[0, 1], [2, 3], [4, 5]], 2, 2),
        ([[0, 1], [2, 3], [4, 5]], 2, 1),
        ([[10, 20], [30, 40]], 2, 100),
        ([[10, 20], [30, 40]], 2, 9),
        ([[1, 100], [2, 3], [4, 5], [6, 7]], 2, 100),
        ([[1, 100], [2, 3], [4, 5], [6, 7]], 2, 1),
        ([[0, 0], [0, 0]], 2, 0),
        ([[7, 9], [8, 10]], 2, 3),
        ([[7, 9], [8, 10]], 2, 2),
    ]

def gen_large(rng):
    intervals = []
    pos = 0
    for _ in range(2000):
        length = rng.randint(1, 10)
        l = pos
        r = pos + length
        intervals.append([l, r])
        pos += length + rng.randint(5, 20)
    return [
        (intervals, 2, 2 ** 62),
        (intervals, 2, 0),
        (intervals, 2, 1),
    ]
