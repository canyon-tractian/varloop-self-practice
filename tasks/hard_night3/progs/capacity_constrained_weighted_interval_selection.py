SPEC = '''capacity_constrained_weighted_interval_selection(intervals, capacities)

Select a maximum-weight subset of weighted intervals while respecting per-time capacity limits.

Signature:
    capacity_constrained_weighted_interval_selection(intervals, capacities)

Input:
    intervals: list of [start, end, weight], where start and end are integers with start < end and weight is an integer.
    capacities: dict mapping integer time t to a nonnegative integer capacity. Unspecified times have capacity 0.

Rules:
    An interval [start, end, weight] covers integer times t such that start <= t < end.
    Choose any subset of intervals.
    For every integer time t, the number of chosen intervals covering t must be at most capacities.get(t, 0).
    Maximize the sum of chosen interval weights.
    Return the maximum total weight as an integer. Return 0 when no interval can be chosen.

Input size limits:
    Up to 2000 intervals.
    Time coordinates are integers from 0 to 2000.
    Capacity values are nonnegative integers up to 10.
    Weights are integers up to 10^6.
    A correct solution must handle the largest sizes in about a second.

Worked example:
    intervals = [[0, 2, 10], [1, 3, 20], [2, 4, 15]]
    capacities = {0: 1, 1: 1, 2: 1, 3: 1}
    The optimal choice is [0, 2, 10] and [2, 4, 15], with total weight 25.
    Return 25.
'''

ENTRY = "capacity_constrained_weighted_interval_selection"

def brute(intervals, capacities):
    n = len(intervals)
    best = 0
    for mask in range(1, 1 << n):
        counts = {}
        total = 0
        for i in range(n):
            if (mask >> i) & 1:
                s, e, w = intervals[i]
                total += w
                for t in range(s, e):
                    counts[t] = counts.get(t, 0) + 1
        ok = True
        for t, c in counts.items():
            if c > capacities.get(t, 0):
                ok = False
                break
        if ok and total > best:
            best = total
    return best

def gen_small(rng):
    tuples = [
        ([], {}),
        ([[0, 1, 5]], {0: 1}),
        ([[0, 1, 5]], {0: 0}),
        ([[0, 2, 10], [1, 3, 20]], {0: 1, 1: 1, 2: 1}),
        ([[0, 2, 10], [2, 4, 15]], {0: 1, 1: 1, 2: 1, 3: 1}),
        ([[0, 2, 10], [1, 3, 10]], {0: 1, 1: 1, 2: 1}),
        ([[0, 3, 5], [0, 3, 7]], {0: 1, 1: 1, 2: 1}),
        ([[0, 2, 100], [0, 2, 1]], {0: 2, 1: 2}),
        ([[0, 1, 10], [1, 2, 20], [2, 3, 30]], {0: 1, 1: 1, 2: 1}),
        ([[0, 2, 10], [1, 2, 20], [1, 3, 30]], {0: 1, 1: 1, 2: 1, 3: 1}),
        ([[0, 1, 0]], {0: 1}),
        ([[0, 2, 5]], {0: 5, 1: 5}),
        ([[0, 4, 1], [1, 2, 100], [2, 3, 100], [3, 4, 100]], {0: 1, 1: 1, 2: 1, 3: 1}),
    ]
    for _ in range(15):
        n = rng.randint(0, 7)
        intervals = []
        for _ in range(n):
            s = rng.randint(0, 6)
            e = rng.randint(s + 1, 7)
            w = rng.randint(0, 20)
            intervals.append([s, e, w])
        capacities = {t: rng.randint(0, 2) for t in range(7)}
        tuples.append((intervals, capacities))
    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        intervals = []
        for _ in range(2000):
            s = rng.randint(0, 1999)
            length = rng.randint(1, 30)
            e = min(s + length, 2000)
            if e <= s:
                e = s + 1
            w = rng.randint(1, 1000)
            intervals.append([s, e, w])
        capacities = {t: rng.randint(1, 3) for t in range(2000)}
        out.append((intervals, capacities))
    return out
