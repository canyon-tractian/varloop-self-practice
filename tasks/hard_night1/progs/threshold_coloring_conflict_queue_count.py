import itertools

SPEC = '''
threshold_coloring_conflict_queue_count(intervals, weights)

You are given n intervals and n integer weights. intervals[i] is a closed integer interval [left, right] with left < right. weights[i] is a positive integer.

Input guarantees:
- 0 <= n <= 100000.
- 1 <= weights[i] <= 3000.
- All intervals with the same weight have identical endpoints.
- Endpoints are integers with 0 <= left < right <= 1000000000.

Two intervals conflict when they overlap and their weights differ by at most 1. Overlap means left_i < right_j and left_j < right_i; touching endpoints do not overlap.

Choose a set of intervals such that:
- all chosen intervals have distinct weights;
- no two chosen intervals conflict.

Return the maximum possible number of chosen intervals.

The largest inputs have n = 100000 and weights in [1, 3000], and must be handled in about one second.

Worked example:
intervals = [[0, 10], [5, 15], [20, 30], [25, 35], [40, 50]]
weights = [1, 2, 3, 4, 5]
Return 3. One optimal choice is weights 1, 3, and 5.
'''

ENTRY = "threshold_coloring_conflict_queue_count"


def brute(intervals, weights):
    n = len(intervals)
    best = 0
    for mask in range(1, 1 << n):
        idxs = [i for i in range(n) if (mask >> i) & 1]
        ws = [weights[i] for i in idxs]
        if len(set(ws)) != len(idxs):
            continue
        ok = True
        for a in range(len(idxs)):
            i = idxs[a]
            li, ri = intervals[i]
            for b in range(a + 1, len(idxs)):
                j = idxs[b]
                lj, rj = intervals[j]
                overlap = li < rj and lj < ri
                if overlap and abs(weights[i] - weights[j]) <= 1:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            best = max(best, len(idxs))
    return best


def gen_small(rng):
    cases = [
        ([], []),
        ([[0, 1]], [1]),
        ([[0, 10], [0, 10]], [1, 1]),
        ([[0, 10], [0, 10], [0, 10]], [2, 2, 2]),
        ([[0, 10], [20, 30]], [1, 2]),
        ([[0, 10], [5, 15]], [1, 2]),
        ([[0, 10], [5, 15]], [1, 3]),
        ([[0, 10], [10, 20]], [1, 2]),
        ([[0, 10], [5, 15], [20, 30]], [1, 2, 3]),
        ([[0, 10], [5, 15], [20, 30], [25, 35]], [1, 2, 3, 4]),
        ([[0, 10], [5, 15], [20, 30], [25, 35], [40, 50]], [1, 2, 3, 4, 5]),
        ([[0, 10], [20, 30], [40, 50], [60, 70]], [1, 2, 3, 4]),
        ([[0, 10], [0, 10], [20, 30]], [1, 1, 2]),
        ([[0, 10], [5, 15], [5, 15]], [1, 2, 2]),
        ([[0, 10], [5, 15], [5, 15], [20, 30]], [1, 2, 2, 3]),
        ([[0, 10], [5, 15], [20, 30], [25, 35], [40, 50], [45, 55]], [1, 2, 3, 4, 5, 6]),
    ]
    while len(cases) < 25:
        k = rng.randint(1, 4)
        weights = list(range(1, k + 1))
        base = []
        for _ in weights:
            l = rng.randint(0, 20)
            r = l + rng.randint(1, 10)
            base.append([l, r])
        n = rng.randint(1, 8)
        intervals = []
        ws = []
        for _ in range(n):
            idx = rng.randrange(k)
            intervals.append(base[idx].copy())
            ws.append(weights[idx])
        cases.append((intervals, ws))
    return cases


def gen_large(rng):
    cases = []
    k = 3000
    n = 100000
    for _ in range(3):
        base = []
        for _ in range(k):
            l = rng.randrange(0, 1000000000)
            r = l + rng.randrange(1, 1000)
            base.append([l, r])
        intervals = []
        weights = []
        for i in range(n):
            w = (i % k) + 1
            intervals.append(base[w - 1].copy())
            weights.append(w)
        cases.append((intervals, weights))
    return cases
