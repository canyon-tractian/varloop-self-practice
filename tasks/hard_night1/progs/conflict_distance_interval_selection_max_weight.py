from itertools import combinations

SPEC = '''
Task: conflict_distance_interval_selection_max_weight(intervals, forbidden)

Input:
- intervals: a list of n triples [l, r, w], where l and r are integers with 0 <= l <= r <= 10^9 and w is an integer weight with -1000 <= w <= 1000. Intervals may be unsorted.
- forbidden: a list of at most 50 nonnegative integers (lags). Each lag is an integer from 0 to 10^9.

For two distinct intervals i and j with endpoints (l_i, r_i) and (l_j, r_j), define lag(i, j):
- if r_i <= l_j: lag = l_j - r_i
- elif r_j <= l_i: lag = l_i - r_j
- else: lag = 0

Thus touching intervals have lag 0, overlapping or nested intervals have lag 0, and disjoint intervals have lag equal to the gap between them.

A subset is valid iff for every unordered pair of distinct selected intervals, lag(i, j) is not in set(forbidden). Return the maximum sum of weights over all valid subsets. The empty subset is always valid and has weight 0, so the return value is at least 0.

Limits: 0 <= n <= 2000; |forbidden| <= 50; coordinates and lags up to 10^9; weights between -1000 and 1000. A correct solution must handle n = 2000 and 50 forbidden lags in about one second.

Worked example: intervals = [[1, 3, 10], [2, 4, 100], [4, 6, 20], [5, 7, 30]], forbidden = [1]. The maximum valid weight is 120, achieved by selecting intervals 2 and 3 (weights 100 and 20).
'''

ENTRY = "conflict_distance_interval_selection_max_weight"

def brute(intervals, forbidden):
    forb = set(forbidden)
    n = len(intervals)
    best = 0
    for size in range(0, n + 1):
        for idxs in combinations(range(n), size):
            total = 0
            for idx in idxs:
                total += intervals[idx][2]
            ok = True
            for a in range(len(idxs)):
                i = idxs[a]
                li, ri, _ = intervals[i]
                for b in range(a + 1, len(idxs)):
                    j = idxs[b]
                    lj, rj, _ = intervals[j]
                    if ri <= lj:
                        lag = lj - ri
                    elif rj <= li:
                        lag = li - rj
                    else:
                        lag = 0
                    if lag in forb:
                        ok = False
                        break
                if not ok:
                    break
            if ok and total > best:
                best = total
    return best

def gen_small(rng):
    cases = [
        ([], []),
        ([], [0, 1, 2]),
        ([[0, 0, 7]], []),
        ([[0, 0, -7]], []),
        ([[0, 10, 5]], [0]),
        ([[0, 10, 5], [0, 10, 9]], [0]),
        ([[0, 10, 5], [0, 10, 9]], [1]),
        ([[0, 5, 5], [5, 10, 9]], [0]),
        ([[0, 5, 5], [5, 10, 9]], [1]),
        ([[0, 5, 5], [6, 10, 9]], [1]),
        ([[0, 5, 5], [6, 10, 9]], [2]),
        ([[0, 5, 5], [7, 10, 9]], [2]),
        ([[0, 5, 5], [7, 10, 9]], [1]),
        ([[0, 5, 5], [6, 8, 100], [7, 9, 1]], [1]),
        ([[0, 5, 5], [6, 8, 100], [7, 9, 1]], [2]),
        ([[0, 5, 5], [6, 8, 100], [7, 9, 1]], [0]),
        ([[0, 5, 5], [6, 8, 100], [7, 9, 1]], []),
        ([[0, 5, 5], [6, 8, 100], [7, 9, 1]], [1, 2]),
        ([[0, 5, 5], [6, 8, 100], [7, 9, 1]], [1, 2, 3]),
        ([[0, 5, 5], [6, 8, 100], [7, 9, 1]], [3]),
        ([[0, 5, 5], [6, 8, 100], [7, 9, 1]], [4]),
        ([[0, 5, 5], [6, 8, 100], [7, 9, 1]], [5]),
        ([[0, 5, 5], [6, 8, 100], [7, 9, 1]], [6]),
        ([[0, 5, 5], [6, 8, 100], [7, 9, 1]], [7]),
        ([[0, 5, 5], [6, 8, 100], [7, 9, 1]], [8]),
        ([[0, 5, 5], [6, 8, 100], [7, 9, 1]], [9]),
        ([[0, 5, 5], [6, 8, 100], [7, 9, 1]], [10]),
        ([[0, 5, 5], [6, 10, 5]], [1]),
        ([[0, 5, 5], [6, 10, 5]], [2]),
        ([[0, 5, 5], [6, 10, 5], [7, 11, 5]], [1]),
    ]
    for _ in range(20):
        n = rng.randint(0, 5)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 6)
            r = l + rng.randint(0, 4)
            w = rng.randint(-5, 15)
            intervals.append([l, r, w])
        forbidden = [x for x in range(0, 5) if rng.random() < 0.35]
        cases.append((intervals, forbidden))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 10**9 - 10**6)
            r = l + rng.randint(0, 10**6)
            w = rng.randint(-1000, 1000)
            intervals.append([l, r, w])
        forbidden = list(range(0, 50))
        cases.append((intervals, forbidden))
    return cases
