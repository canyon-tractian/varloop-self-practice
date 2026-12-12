SPEC = '''
interval_conflict_min_weight_cover(intervals, conflicts)

intervals is a list of [left, right, weight], where left <= right and weight is a nonnegative integer.
conflicts is a list of [i, j], where i != j, meaning intervals i and j conflict.

Return the minimum total weight of a subset S of interval indices such that for every conflict [i, j], at least one of i and j is in S.
If several subsets attain the minimum, return only the minimum weight, not the subset.

Input limits: 0 <= len(intervals) <= 2000; 0 <= len(conflicts) <= 6000; left and right are integers in [0, 1000000000]; weights are integers in [0, 1000000000].
A correct solution must handle the largest inputs in about one second.

Worked example:
intervals = [[0, 10, 5], [1, 2, 1], [3, 4, 1]]
conflicts = [[0, 1], [0, 2]]
Choosing interval 0 covers both conflicts at weight 5. Choosing intervals 1 and 2 covers both conflicts at weight 1 + 1 = 2.
Return 2.
'''

ENTRY = "interval_conflict_min_weight_cover"

def brute(intervals, conflicts):
    n = len(intervals)
    best = None
    for mask in range(1, 1 << n):
        ok = True
        for i, j in conflicts:
            if not (((mask >> i) & 1) or ((mask >> j) & 1)):
                ok = False
                break
        if ok:
            total = 0
            for k in range(n):
                if (mask >> k) & 1:
                    total += intervals[k][2]
            if best is None or total < best:
                best = total
    if best is None:
        return 0
    return best

def gen_small(rng):
    cases = [
        ([], []),
        ([[0, 5, 4]], []),
        ([[0, 5, 4], [1, 2, 9]], []),
        ([[0, 5, 4], [1, 2, 9]], [[0, 1]]),
        ([[0, 5, 4], [1, 2, 4]], [[0, 1]]),
        ([[0, 5, 0], [1, 2, 100]], [[0, 1]]),
        ([[0, 5, 10**9], [1, 2, 10**9]], [[0, 1]]),
        ([[0, 5, 3], [1, 2, 4]], [[0, 1]]),
        ([[0, 5, 9], [1, 2, 8], [3, 4, 7]], []),
        ([[0, 5, 5], [1, 2, 1], [3, 4, 5]], [[0, 1], [1, 2]]),
        ([[0, 5, 2], [1, 2, 3], [3, 4, 4]], [[0, 1], [0, 2], [1, 2]]),
        ([[0, 5, 6], [1, 2, 1], [3, 4, 6], [5, 6, 2]], [[0, 1], [2, 3]]),
        ([[0, 5, 1], [1, 2, 2], [3, 4, 3], [5, 6, 4]], [[0, 1], [1, 2], [2, 3]]),
        ([[0, 5, 8], [1, 2, 8], [3, 4, 8]], [[0, 1], [0, 2], [1, 2]]),
        ([[0, 5, 7], [1, 2, 7]], [[0, 1]]),
        ([[0, 5, 1], [1, 2, 1], [3, 4, 1]], [[0, 1], [0, 2], [1, 2]]),
        ([[0, 5, 2], [1, 2, 2], [3, 4, 2]], [[0, 1], [0, 2]]),
        ([[0, 5, 2], [1, 2, 2], [3, 4, 2]], [[0, 1], [1, 2]]),
        ([[0, 5, 2], [1, 2, 2], [3, 4, 2]], [[0, 2]]),
        ([[0, 5, 2], [1, 2, 2], [3, 4, 2]], [[0, 1], [0, 2], [1, 2]]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        intervals = []
        for _ in range(n):
            left = rng.randint(0, 10)
            right = left + rng.randint(0, 5)
            weight = rng.choice([0, 1, 2, 5, 10])
            intervals.append([left, right, weight])
        conflicts = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.35:
                    conflicts.append([i, j])
        cases.append((intervals, conflicts))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        intervals = [[i, i + 3, rng.randint(1, 100)] for i in range(n)]
        conflicts = []
        for i in range(n):
            for d in (1, 2, 3):
                j = i + d
                if j < n:
                    conflicts.append([i, j])
        cases.append((intervals, conflicts))
    return cases
