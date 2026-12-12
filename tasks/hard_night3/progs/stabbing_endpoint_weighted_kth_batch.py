SPEC = '''
Task: stabbing_endpoint_weighted_kth_batch(intervals, endpoint_weights, k)

intervals: list of [left, right], integers, left <= right.
endpoint_weights: dict mapping integer coordinate -> nonnegative integer weight.
A point x is stabbed by all intervals iff left <= x <= right for every interval.
Among points stabbed by all intervals that are keys of endpoint_weights, consider their weights.
Return the kth smallest weight, 1-based. If fewer than k such points exist, return None.
If k < 1, return None.
If intervals is empty, every integer point is stabbed by all intervals, so all endpoint_weights keys are candidates.
Ties are kept as duplicates in the sorted list.
Limits: len(intervals) <= 5000; len(endpoint_weights) <= 5000; absolute coordinates up to 10^12; weights up to 10^9; k up to 10^6. The solution must handle the largest sizes in about one second.
Example: intervals=[[0,10],[2,8]], endpoint_weights={3:9,5:5,7:1,9:7}, k=2. The intersection is [2,8]; endpoint keys inside are 3,5,7 with weights 9,5,1; sorted weights are [1,5,9]; the 2nd smallest is 5.
'''

ENTRY = "stabbing_endpoint_weighted_kth_batch"

def brute(intervals, endpoint_weights, k):
    if not isinstance(k, int) or k < 1:
        return None
    if not intervals:
        lo = None
        hi = None
    else:
        lo = max(iv[0] for iv in intervals)
        hi = min(iv[1] for iv in intervals)
        if lo > hi:
            return None
    weights = []
    if lo is None:
        weights = list(endpoint_weights.values())
    else:
        for x in range(lo, hi + 1):
            if x in endpoint_weights:
                weights.append(endpoint_weights[x])
    weights.sort()
    if len(weights) < k:
        return None
    return weights[k - 1]

def gen_small(rng):
    cases = [
        ([], {}, 1),
        ([], {5: 7, 9: 3}, 1),
        ([], {5: 7, 9: 3}, 3),
        ([[0, 10]], {}, 1),
        ([[0, 10]], {5: 4}, 1),
        ([[0, 10]], {5: 4}, 2),
        ([[0, 10], [2, 8]], {3: 9, 5: 5, 7: 1}, 2),
        ([[0, 10], [2, 8]], {3: 9, 5: 5, 7: 1}, 3),
        ([[0, 10], [2, 8]], {3: 9, 5: 5, 7: 1}, 4),
        ([[0, 5], [6, 10]], {7: 1}, 1),
        ([[3, 3], [2, 4]], {3: 8}, 1),
        ([[0, 10]], {1: 5, 2: 5, 3: 5}, 2),
        ([[0, 0]], {0: 10 ** 9}, 1),
        ([[10 ** 9, 10 ** 9 + 10]], {10 ** 9: 2, 10 ** 9 + 10: 2}, 2),
        ([[0, 10]], {11: 1, -1: 2, 5: 3}, 1),
        ([[0, 10]], {0: 4, 10: 6}, 1),
        ([[0, 10], [0, 10]], {5: 2}, 1),
        ([[5, 5], [5, 5]], {5: 9}, 1),
        ([[0, 10]], {}, 1),
        ([[-3, 4], [-1, 2]], {-1: 6, 0: 1, 2: 6}, 2),
    ]
    while len(cases) < 30:
        n_intervals = rng.randint(1, 4)
        intervals = []
        for _ in range(n_intervals):
            left = rng.randint(0, 8)
            right = left + rng.randint(0, 4)
            intervals.append([left, right])
        keys = list(range(0, 13))
        rng.shuffle(keys)
        endpoint_weights = {x: rng.randint(0, 5) for x in keys[:rng.randint(0, 6)]}
        k = rng.randint(1, 6)
        cases.append((intervals, endpoint_weights, k))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        m = 5000
        n = 5000
        base = rng.randint(10 ** 11, 2 * 10 ** 11)
        big = 10 ** 10
        intervals = []
        for i in range(n):
            intervals.append([base - (i + 1), base + big + i])
        endpoint_weights = {base + j: rng.randint(0, 10 ** 9) for j in range(m)}
        k = rng.randint(1, m)
        cases.append((intervals, endpoint_weights, k))
    return cases
