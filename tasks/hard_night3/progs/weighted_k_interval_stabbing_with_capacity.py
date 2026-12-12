import itertools

SPEC = '''
weighted_k_interval_stabbing_with_capacity(intervals, weights, k, C)

intervals: list of [l, r] inclusive integer endpoints, with l <= r.
weights: list of nonnegative integers, same length as intervals.
k: nonnegative integer, maximum number of distinct integer points to choose.
C: nonnegative integer, maximum number of distinct intervals that may be stabbed.

A chosen point p is an integer coordinate in [min(l), max(r)]. An interval [l, r] is stabbed if at least one chosen point p satisfies l <= p <= r. The capacity C limits the number of distinct stabbed intervals, not their total weight. Return the maximum possible sum of weights of stabbed intervals. The empty point set is always feasible and returns 0.

Input size limits: n <= 250, k <= 6, C <= n, coordinate range length <= 1000, weights <= 1000. A good solution must handle the largest sizes in about a second.

Worked example:
intervals = [[1, 4], [2, 5], [3, 6]]
weights = [10, 20, 30]
k = 1
C = 2
Choose p = 5: it stabs [2, 5] and [3, 6], count 2 <= C, weight 20 + 30 = 50.
Return 50.
'''

ENTRY = "weighted_k_interval_stabbing_with_capacity"

def brute(intervals, weights, k, C):
    if not intervals:
        return 0
    lo = min(l for l, r in intervals)
    hi = max(r for l, r in intervals)
    points = list(range(lo, hi + 1))
    best = 0
    max_size = min(k, len(points))
    for size in range(0, max_size + 1):
        for combo in itertools.combinations(points, size):
            count = 0
            weight = 0
            for (l, r), w in zip(intervals, weights):
                if any(l <= p <= r for p in combo):
                    count += 1
                    weight += w
            if count <= C and weight > best:
                best = weight
    return best

def gen_small(rng):
    cases = [
        ([], [], 0, 0),
        ([], [], 2, 5),
        ([[0, 0]], [7], 1, 1),
        ([[0, 1]], [5], 0, 10),
        ([[0, 2], [1, 3]], [10, 20], 1, 1),
        ([[0, 2], [1, 3]], [10, 20], 1, 2),
        ([[0, 2], [1, 3]], [10, 20], 2, 2),
        ([[0, 1], [2, 3], [4, 5]], [1, 2, 3], 2, 2),
        ([[0, 5], [0, 5]], [9, 9], 1, 1),
        ([[0, 3], [1, 2], [2, 4]], [5, 100, 5], 1, 2),
        ([[0, 4], [1, 2], [3, 4]], [8, 1, 8], 2, 3),
        ([[0, 0], [0, 0], [0, 0]], [1, 2, 3], 1, 2),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        intervals = []
        weights = []
        for _ in range(n):
            l = rng.randint(0, 4)
            r = rng.randint(l, 4)
            intervals.append([l, r])
            weights.append(rng.randint(0, 20))
        k = rng.randint(0, 2)
        C = rng.randint(0, 4)
        cases.append((intervals, weights, k, C))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 250
        intervals = []
        weights = []
        for _ in range(n):
            l = rng.randint(0, 900)
            r = l + rng.randint(0, 99)
            intervals.append([l, r])
            weights.append(rng.randint(1, 100))
        cases.append((intervals, weights, 4, n))
    return cases
