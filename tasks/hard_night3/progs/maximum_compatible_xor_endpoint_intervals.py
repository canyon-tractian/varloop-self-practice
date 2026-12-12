import random

SPEC = '''
maximum_compatible_xor_endpoint_intervals(intervals, weights)

You are given n intervals. Each interval is a list [left, right] with integers 0 <= left < right <= 15.
Each interval has a nonnegative integer weight. The endpoint-xor value of an interval is left XOR right.

Two intervals are compatible when they do not overlap, where touching endpoints are compatible:
for intervals [l1, r1] and [l2, r2], compatibility means r1 <= l2 or r2 <= l1.

Choose a maximum-weight subset of intervals such that:
1. every pair of chosen intervals is compatible;
2. every pair of chosen intervals has a distinct endpoint-xor value.

Return the maximum possible sum of the chosen interval weights as an integer.
The empty subset is always allowed and has weight 0.

Input limits: n <= 120, endpoints are integers in [0, 15], weights are integers in [0, 100].
A correct solution must handle the largest inputs in about one second.

Worked example:
maximum_compatible_xor_endpoint_intervals(
    [[0, 1], [2, 3], [0, 2], [1, 3], [0, 3]],
    [5, 4, 6, 7, 8]
) == 12

Reason: [0, 1] with weight 5 and [1, 3] with weight 7 are compatible and have endpoint-xor values 1 and 2, so they can both be chosen. No larger compatible distinct-xor subset exists.
'''

ENTRY = "maximum_compatible_xor_endpoint_intervals"


def brute(intervals, weights):
    n = len(intervals)
    best = 0
    for mask in range(1, 1 << n):
        chosen = [i for i in range(n) if (mask >> i) & 1]
        labels = []
        for i in chosen:
            l, r = intervals[i]
            labels.append(l ^ r)
        if len(set(labels)) != len(labels):
            continue
        ok = True
        for a in range(len(chosen)):
            l1, r1 = intervals[chosen[a]]
            for b in range(a + 1, len(chosen)):
                l2, r2 = intervals[chosen[b]]
                if not (r1 <= l2 or r2 <= l1):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            best = max(best, sum(weights[i] for i in chosen))
    return best


def gen_small(rng):
    tuples = [
        ([], []),
        ([[0, 1]], [0]),
        ([[0, 1]], [10]),
        ([[0, 1], [1, 2]], [3, 4]),
        ([[0, 2], [1, 3]], [10, 10]),
        ([[0, 1], [2, 3]], [5, 5]),
        ([[0, 2], [2, 3]], [6, 7]),
        ([[0, 3], [1, 2]], [100, 1]),
        ([[0, 4], [1, 2], [3, 5]], [9, 8, 7]),
        ([[0, 1], [2, 3], [4, 5]], [1, 2, 3]),
        ([[0, 2], [2, 4], [4, 6]], [1, 2, 3]),
        ([[0, 15], [1, 14], [2, 13]], [1, 2, 3]),
        ([[0, 15], [15, 16]], [100, 1]),
        ([[0, 1], [2, 3], [4, 5], [6, 7]], [4, 3, 2, 1]),
        ([[0, 2], [2, 4], [4, 6], [6, 8]], [1, 1, 1, 1]),
        ([[0, 3], [3, 6], [6, 9]], [2, 5, 4]),
        ([[0, 5], [1, 2], [3, 4], [5, 6]], [8, 1, 2, 3]),
        ([[0, 4], [2, 6], [4, 8]], [7, 6, 5]),
        ([[0, 2], [1, 3], [2, 4]], [3, 4, 5]),
        ([[0, 1], [1, 2], [2, 3], [3, 4]], [1, 2, 3, 4]),
        ([[0, 6], [2, 4], [4, 8]], [9, 8, 7]),
        ([[0, 3], [3, 6], [6, 9], [9, 12]], [1, 2, 3, 4]),
        ([[0, 2], [2, 4], [4, 6], [6, 8], [8, 10]], [5, 5, 5, 5, 5]),
        ([[0, 1], [2, 3], [4, 5], [6, 7], [8, 9]], [9, 8, 7, 6, 5]),
        ([[0, 4], [1, 5], [2, 6], [3, 7]], [1, 2, 3, 4]),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 6)
        intervals = []
        weights = []
        for _ in range(n):
            l = rng.randint(0, 4)
            r = rng.randint(l + 1, 5)
            intervals.append([l, r])
            weights.append(rng.randint(0, 20))
        tuples.append((intervals, weights))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        intervals = []
        weights = []
        for l in range(0, 15):
            for r in range(l + 1, 16):
                intervals.append([l, r])
                weights.append(rng.randint(1, 100))
        tuples.append((intervals, weights))
    return tuples
