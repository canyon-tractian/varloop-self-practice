import itertools

SPEC = '''
bitwise_priority_queue_disjoint_intervals(intervals, weights, target)

You are given n intervals and n nonnegative integer weights. Each interval is a half-open interval [l, r) with integer endpoints 0 <= l < r <= 10^9. Two intervals are disjoint iff, after sorting by left endpoint, every later interval starts at or after the previous interval ends: next.l >= previous.r.

The XOR of a set of weights is the bitwise XOR of all selected weights; the XOR of the empty set is 0. The total weight of a set is the sum of its selected weights; the empty set has weight 0.

Choose a pairwise disjoint set of intervals whose weights have XOR exactly equal to target. Return the maximum possible total weight of such a set. If no such set exists, return -1. The empty set is allowed when target == 0, so the answer is then at least 0.

Input limits: 0 <= n <= 200000; 0 <= weights[i] <= 15; 0 <= target <= 15. The solution must handle the largest sizes in about a second.

Example:
bitwise_priority_queue_disjoint_intervals([[1, 4], [3, 6], [5, 8]], [1, 2, 3], 2) == 4
Reason: intervals [1, 4) and [5, 8) are disjoint, and 1 XOR 3 == 2, so the total weight is 1 + 3 == 4.
'''

ENTRY = "bitwise_priority_queue_disjoint_intervals"


def brute(intervals, weights, target):
    n = len(intervals)
    best = 0 if target == 0 else -1
    for mask in range(1, 1 << n):
        total = 0
        x = 0
        sel = []
        for i in range(n):
            if (mask >> i) & 1:
                l, r = intervals[i]
                w = weights[i]
                total += w
                x ^= w
                sel.append((l, r))
        if x != target:
            continue
        sel.sort()
        ok = True
        for j in range(1, len(sel)):
            if sel[j][0] < sel[j - 1][1]:
                ok = False
                break
        if ok and total > best:
            best = total
    return best


def gen_small(rng):
    cases = [
        ([], [], 0),
        ([], [], 1),
        ([[1, 2]], [0], 0),
        ([[1, 2]], [5], 5),
        ([[1, 2]], [5], 6),
        ([[1, 2]], [15], 15),
        ([[1, 2]], [15], 14),
        ([[1, 2], [2, 3]], [1, 2], 3),
        ([[1, 3], [2, 4]], [1, 2], 3),
        ([[1, 4], [3, 6], [5, 8]], [1, 2, 3], 2),
        ([[1, 4], [3, 6], [5, 8]], [1, 2, 3], 3),
        ([[1, 2], [1, 2]], [7, 7], 0),
        ([[1, 2], [2, 3], [3, 4]], [1, 2, 4], 7),
        ([[1, 2], [2, 3]], [15, 15], 0),
        ([[1, 2], [2, 3], [3, 4]], [0, 0, 0], 0),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 7)
        intervals = []
        weights = []
        for _ in range(n):
            l = rng.randint(0, 10)
            r = l + rng.randint(1, 5)
            intervals.append([l, r])
            weights.append(rng.randint(0, 3))
        target = rng.randint(0, 3)
        cases.append((intervals, weights, target))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        intervals = []
        weights = []
        for _ in range(n):
            l = rng.randint(1, 500000)
            r = l + rng.randint(1, 100)
            intervals.append([l, r])
            weights.append(rng.randint(0, 15))
        target = rng.randint(0, 15)
        cases.append((intervals, weights, target))
    return cases
