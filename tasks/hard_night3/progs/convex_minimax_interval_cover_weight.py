SPEC = '''
convex_minimax_interval_cover_weight(points, intervals)

points is a sorted list of integers. intervals is a list of triples (l, r, w), where l <= r and w is a positive integer.
Choose a subset S of intervals such that every point in points is covered at least once by at least one chosen interval.
For each point i, let load_i(S) be the number of chosen intervals whose inclusive interval contains points[i].
The load sequence load_1, ..., load_n must be convex: for every i with 2 <= i <= n-1,
load_{i-1} + load_{i+1} >= 2 * load_i.
Among all valid subsets S, minimize sum_{(l,r,w) in S} w.
Return that minimum total weight as an integer. Return -1 if no valid subset exists.

Limits: 0 <= len(points) <= 40, 0 <= len(intervals) <= 40, weights are positive integers up to 1000.
The largest sizes must be handled in about a second.

Worked example:
points = [1, 2, 3]
intervals = [(1, 2, 5), (2, 3, 5), (1, 3, 10)]
The valid minimum-weight cover is {(1, 3, 10)}, with loads [1, 1, 1], so the return value is 10.
'''

ENTRY = "convex_minimax_interval_cover_weight"

def brute(points, intervals):
    points = list(points)
    intervals = list(intervals)
    n = len(points)
    m = len(intervals)
    best = None
    for mask in range(0, 1 << m):
        loads = [0] * n
        weight = 0
        for j in range(m):
            if (mask >> j) & 1:
                l, r, w = intervals[j]
                weight += w
                for i, p in enumerate(points):
                    if l <= p <= r:
                        loads[i] += 1
        if any(x == 0 for x in loads):
            continue
        ok = True
        for i in range(1, n - 1):
            if loads[i - 1] + loads[i + 1] < 2 * loads[i]:
                ok = False
                break
        if not ok:
            continue
        if best is None or weight < best:
            best = weight
    if best is None:
        return -1
    return best

def gen_small(rng):
    cases = [
        ([], []),
        ([5], []),
        ([5], [(5, 5, 3)]),
        ([1, 2], [(1, 2, 4)]),
        ([1, 2], [(1, 1, 2), (2, 2, 3)]),
        ([1, 2, 3], [(1, 2, 5), (2, 3, 5), (1, 3, 10)]),
        ([1, 2, 3], [(1, 3, 7)]),
        ([1, 2, 3, 4], [(1, 4, 9)]),
        ([1, 2, 3, 4], [(1, 2, 1), (3, 4, 1), (1, 4, 10)]),
        ([1, 2, 3], [(1, 3, 1), (1, 2, 100), (2, 3, 100)]),
        ([1, 2, 3, 4, 5], [(1, 5, 2)]),
        ([1, 2, 3, 4, 5], [(1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1)]),
        ([1, 2, 3, 4, 5], [(1, 3, 5), (3, 5, 5), (1, 5, 20)]),
        ([10, 20, 30], [(10, 30, 1)]),
        ([10, 20, 30], [(10, 20, 1), (20, 30, 1)]),
        ([1, 2, 3, 4], [(1, 4, 5), (1, 2, 1), (3, 4, 1)]),
        ([1, 2, 3, 4], [(1, 2, 1), (2, 3, 1), (3, 4, 1), (1, 4, 100)]),
        ([1, 2, 3, 4, 5, 6], [(1, 6, 3)]),
        ([1, 2, 3, 4, 5, 6], [(1, 3, 2), (4, 6, 2), (1, 6, 100)]),
        ([1, 2, 3, 4, 5, 6], [(1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1), (5, 6, 1)]),
        ([1, 2, 3, 4, 5, 6], [(1, 6, 1), (1, 3, 100), (4, 6, 100)]),
        ([1, 2, 3, 4, 5, 6], [(1, 2, 10), (2, 3, 10), (3, 4, 10), (4, 5, 10), (5, 6, 10), (1, 6, 100)]),
        ([1, 2, 3, 4, 5, 6], [(1, 6, 1)]),
        ([1, 2, 3, 4, 5, 6], [(1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1), (5, 6, 1), (1, 6, 100)]),
        ([1, 2, 3, 4, 5, 6], [(1, 3, 1), (4, 6, 1), (1, 6, 50)]),
        ([1, 2, 3, 4, 5, 6], [(1, 6, 2), (1, 2, 1), (5, 6, 1)]),
    ]
    for _ in range(12):
        n = rng.randint(1, 5)
        points = list(range(1, n + 1))
        m = rng.randint(0, 5)
        intervals = []
        for _ in range(m):
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            w = rng.randint(1, 9)
            intervals.append((l, r, w))
        cases.append((points, intervals))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 40
        m = 40
        points = list(range(1, n + 1))
        intervals = [(1, n, 1)]
        while len(intervals) < m:
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            w = rng.randint(1, 20)
            intervals.append((l, r, w))
        cases.append((points, intervals))
    return cases
