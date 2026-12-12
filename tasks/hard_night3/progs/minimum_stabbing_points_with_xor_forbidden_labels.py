import itertools

SPEC = '''
minimum_stabbing_points_with_xor_forbidden_labels(intervals, forbidden_labels)

You are given a list of inclusive integer intervals. Each interval [l, r] has label (l XOR r).
A list of forbidden labels is also given. Intervals whose label is forbidden are "blocked": they must not be stabbed by any chosen point.
All other intervals must be stabbed by at least one chosen point.

A chosen point must be an endpoint of at least one interval, i.e. it must equal some interval's l or r.
Choose the minimum number of such endpoint positions that stab every non-blocked interval while stabbing no blocked interval.
Return that minimum integer, or -1 if no such set exists.

Input limits: 0 <= len(intervals) <= 3000; 0 <= l <= r <= 10**9; forbidden_labels has at most 1000 entries; labels are nonnegative integers.
The solution must handle the largest inputs in about one second.

Worked example:
intervals = [[0, 10], [2, 3], [5, 7]]
forbidden_labels = [1]
Labels are 10, 1, and 2. The interval [2, 3] is blocked. Choose point 5: it stabs [0, 10] and [5, 7], and does not stab [2, 3]. One point is enough, so the return value is 1.
'''

ENTRY = "minimum_stabbing_points_with_xor_forbidden_labels"

def brute(intervals, forbidden_labels):
    candidate = sorted({x for interval in intervals for x in interval})
    forbidden = set(forbidden_labels)
    good = []
    bad = []
    for l, r in intervals:
        if (l ^ r) in forbidden:
            bad.append((l, r))
        else:
            good.append((l, r))

    for size in range(0, len(candidate) + 1):
        for combo in itertools.combinations(candidate, size):
            points = list(combo)
            ok = True
            for l, r in good:
                if not any(l <= p <= r for p in points):
                    ok = False
                    break
            if not ok:
                continue
            for l, r in bad:
                if any(l <= p <= r for p in points):
                    ok = False
                    break
            if ok:
                return size
    return -1

def gen_small(rng):
    manual = [
        ([], []),
        ([[0, 0]], []),
        ([[0, 0]], [0]),
        ([[0, 10]], [10]),
        ([[0, 10]], [1]),
        ([[0, 10], [2, 3], [5, 7]], [1]),
        ([[0, 10], [2, 3], [5, 7]], [10]),
        ([[0, 5], [5, 10]], []),
        ([[0, 5], [6, 10]], []),
        ([[0, 10], [0, 10]], []),
        ([[0, 10], [0, 10]], [10]),
        ([[0, 10], [0, 2], [0, 4], [0, 6]], []),
        ([[0, 10], [0, 2], [0, 4], [0, 6]], [10]),
        ([[0, 10], [1, 2], [3, 4], [5, 6]], [3]),
        ([[0, 10], [1, 2], [3, 4], [5, 6]], [3, 7]),
        ([[0, 10], [1, 2], [3, 4], [5, 6]], [10, 3, 7]),
        ([[0, 1], [2, 3], [4, 5]], []),
        ([[0, 2], [1, 3], [2, 4]], []),
    ]
    tuples = list(manual)
    while len(tuples) < 30:
        n = rng.randint(0, 4)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 4)
            r = rng.randint(l, 4)
            intervals.append([l, r])
        forbidden = [rng.randint(0, 15) for _ in range(rng.randint(0, 3))]
        tuples.append((intervals, forbidden))
    return tuples

def gen_large(rng):
    disjoint = [[i * 10, i * 10 + 5] for i in range(3000)]
    identical = [[0, 10 ** 9] for _ in range(3000)]
    nested = [[0, i + 1] for i in range(3000)]
    return [(disjoint, []), (identical, []), (nested, [])]
