import random

SPEC = '''
interval_weight_conflict_coloring_min_excess(intervals, weights)

Task:
  intervals is a list of n half-open integer intervals [start, end), with start < end.
  weights is a list of n integers, one weight per interval.
  Every interval is assigned a conflict weight: 1 if it is kept, 0 if it is rejected.
  Two kept intervals may not overlap. Two intervals overlap iff
      intervals[i][0] < intervals[j][1] and intervals[j][0] < intervals[i][1].
  Intervals that merely touch at an endpoint do not overlap.
  Choose a kept set K that maximizes |K|. Among all kept sets with that maximum size,
  choose one with maximum sum of weights. Rejected intervals are the complement of K.
  Return the tuple (min_rejects, best_kept_weight), where min_rejects = n - |K| and
  best_kept_weight = sum(weights[i] for i in K).

Rules:
  - All intervals are valid: 0 <= start < end <= 10**9.
  - Weights are integers in [-10**9, 10**9].
  - The empty kept set is always allowed.
  - If several maximum-size kept sets exist, prefer the one with larger total weight.
  - Return only the tuple; do not return the kept indices.

Input size limits:
  - 0 <= n <= 2000.
  - The solution must handle n = 2000 in about one second.

Worked example:
  intervals = [[1, 4], [2, 5], [3, 6], [7, 8]]
  weights   = [10, 20, 30, 5]
  The three intervals [1, 4], [2, 5], [3, 6] mutually overlap, while [7, 8] is disjoint from all of them.
  The maximum kept size is 2. The best weight is 30 + 5 = 35, by keeping [3, 6] and [7, 8].
  Return (2, 35).
'''

ENTRY = "interval_weight_conflict_coloring_min_excess"


def brute(intervals, weights):
    n = len(intervals)
    best_count = 0
    best_weight = 0
    for mask in range(1 << n):
        idxs = [i for i in range(n) if (mask >> i) & 1]
        ok = True
        for a in range(len(idxs)):
            i = idxs[a]
            for b in range(a + 1, len(idxs)):
                j = idxs[b]
                if intervals[i][0] < intervals[j][1] and intervals[j][0] < intervals[i][1]:
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        count = len(idxs)
        weight = sum(weights[i] for i in idxs)
        if count > best_count or (count == best_count and weight > best_weight):
            best_count = count
            best_weight = weight
    return (n - best_count, best_weight)


def gen_small(rng):
    cases = [
        ([], []),
        ([[0, 1]], [0]),
        ([[0, 10], [10, 20]], [5, 7]),
        ([[0, 10], [5, 15]], [3, 4]),
        ([[0, 10], [5, 15]], [4, 4]),
        ([[0, 10], [1, 2], [3, 4], [5, 6]], [1, 2, 3, 4]),
        ([[0, 10], [1, 2], [3, 4], [5, 6]], [100, 1, 2, 3]),
        ([[0, 5], [1, 2], [2, 3], [3, 4]], [9, 1, 1, 1]),
        ([[0, 10], [2, 3], [4, 5], [6, 7]], [1, 10, 20, 30]),
        ([[0, 10], [0, 10]], [5, 6]),
        ([[0, 10], [0, 10], [0, 10]], [1, 2, 3]),
        ([[0, 10], [1, 2], [2, 3], [3, 4], [4, 5]], [100, 1, 1, 1, 1]),
        ([[0, 10], [5, 15], [20, 30]], [1, 2, 3]),
        ([[0, 10], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6]], [100, 1, 1, 1, 1, 1]),
        ([[0, 10], [1, 2]], [5, -100]),
        ([[0, 10], [1, 2]], [-5, -100]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 5)
        intervals = []
        weights = []
        for _ in range(n):
            s = rng.randint(0, 5)
            e = s + rng.randint(1, 3)
            intervals.append([s, e])
            weights.append(rng.randint(-3, 6))
        cases.append((intervals, weights))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        intervals = []
        weights = []
        for _ in range(n):
            s = rng.randint(0, 1000)
            e = s + rng.randint(1, 50)
            intervals.append([s, e])
            weights.append(1)
        cases.append((intervals, weights))
    return cases
