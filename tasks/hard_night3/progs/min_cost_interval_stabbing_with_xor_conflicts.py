SPEC = '''
min_cost_interval_stabbing_with_xor_conflicts(intervals, point_costs, forbidden_xors)

intervals: list of [l, r, label], where l and r are integers with l <= r and label is a nonnegative integer.
point_costs: dict mapping integer candidate point p to a positive integer cost of choosing p.
forbidden_xors: list of nonnegative integers.

A point p stabs interval [l, r, label] iff l <= p <= r.
Two intervals are xor-conflicting iff label_i XOR label_j is in forbidden_xors.
A chosen point may stab a set of intervals only if no two of those intervals are xor-conflicting.
Choose a minimum-cost subset of candidate points such that every interval is stabbed by at least one chosen point and every chosen point satisfies the non-conflicting condition.
Return the minimum total cost as an integer, or -1 if no such subset exists.

Input size limits: up to 2000 intervals, up to 4000 candidate points, labels up to 2^20, costs up to 100, and up to 20 forbidden xors. The solution must handle the largest sizes in about one second.

Worked example:
intervals = [[1, 4, 1], [3, 5, 2]]
point_costs = {2: 10, 3: 1, 4: 10, 5: 7}
forbidden_xors = [3]
Return 17. Point 3 and point 4 both stab both intervals, but 1 XOR 2 = 3 is forbidden, so they cannot be chosen. Point 2 stabs only the first interval for 10 and point 5 stabs only the second interval for 7.
'''

ENTRY = "min_cost_interval_stabbing_with_xor_conflicts"

def brute(intervals, point_costs, forbidden_xors):
    if not intervals:
        return 0

    pts = list(point_costs.keys())
    forbidden = set(forbidden_xors)

    def stabbed_indices(p):
        return [i for i, (l, r, _) in enumerate(intervals) if l <= p <= r]

    def point_is_valid(p):
        labels = [intervals[i][2] for i in stabbed_indices(p)]
        for i in range(len(labels)):
            for j in range(i + 1, len(labels)):
                if (labels[i] ^ labels[j]) in forbidden:
                    return False
        return True

    best = None
    for mask in range(1, 1 << len(pts)):
        chosen = [pts[i] for i in range(len(pts)) if (mask >> i) & 1]
        if any(not point_is_valid(p) for p in chosen):
            continue
        covered = [False] * len(intervals)
        for p in chosen:
            for i in stabbed_indices(p):
                covered[i] = True
        if all(covered):
            cost = sum(point_costs[p] for p in chosen)
            if best is None or cost < best:
                best = cost
    return -1 if best is None else best

def gen_small(rng):
    return [
        ([], {}, []),
        ([], {1: 5}, [1]),
        ([[1, 1, 0]], {1: 7}, []),
        ([[1, 1, 0]], {2: 7}, []),
        ([[1, 2, 0]], {1: 3, 2: 4}, []),
        ([[1, 2, 0]], {1: 3, 2: 3}, []),
        ([[1, 2, 0], [2, 3, 0]], {2: 5}, []),
        ([[1, 2, 0], [2, 3, 0]], {1: 5, 3: 5}, []),
        ([[1, 4, 1], [3, 5, 2]], {2: 10, 3: 1, 4: 10, 5: 7}, [3]),
        ([[1, 4, 1], [3, 5, 2]], {2: 10, 3: 1, 4: 10, 5: 7}, []),
        ([[1, 4, 1], [3, 5, 2]], {2: 10, 3: 1, 4: 10, 5: 7}, [5]),
        ([[1, 4, 1], [3, 5, 2]], {2: 10, 3: 1, 4: 10, 5: 7}, [3, 5]),
        ([[1, 2, 0], [2, 3, 1], [3, 4, 2]], {2: 1, 3: 1}, []),
        ([[1, 2, 0], [2, 3, 1], [3, 4, 2]], {2: 1, 3: 1}, [1]),
        ([[1, 10, 0]], {1: 100, 10: 1}, []),
        ([[1, 10, 0]], {1: 1, 10: 100}, []),
        ([[1, 10, 0]], {5: 50}, []),
        ([[1, 10, 0], [2, 9, 0]], {5: 10}, []),
        ([[1, 10, 0], [2, 9, 0]], {1: 10, 10: 10}, []),
        ([[1, 10, 0], [2, 9, 0]], {1: 10, 10: 10, 5: 100}, []),
        ([[1, 10, 0], [2, 9, 0]], {1: 10, 10: 10, 5: 5}, []),
        ([[1, 10, 0], [2, 9, 0]], {1: 10, 10: 10, 5: 5}, [0]),
        ([[1, 10, 0], [2, 9, 1]], {5: 5}, [1]),
        ([[1, 10, 0], [2, 9, 1]], {1: 5, 10: 5, 5: 100}, [1]),
        ([[1, 3, 7], [2, 4, 8]], {2: 2, 3: 2}, [15]),
        ([[1, 3, 7], [2, 4, 8]], {2: 2, 3: 2}, [1]),
        ([[1, 5, 255]], {1: 1, 5: 1}, [255]),
        ([[1, 5, 255], [2, 4, 255]], {3: 1}, [0]),
        ([[1, 5, 255], [2, 4, 255]], {3: 1}, [1]),
        ([[1, 6, 3], [2, 5, 5], [3, 4, 6]], {2: 4, 3: 2, 4: 4}, [6]),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        intervals = []
        points = set()
        for _ in range(2000):
            l = rng.randint(0, 8000)
            r = l + rng.randint(0, 500)
            label = rng.randint(0, 255)
            intervals.append([l, r, label])
            points.add(l)
            points.add(r)
        point_costs = {p: rng.randint(1, 20) for p in points}
        cases.append((intervals, point_costs, []))
    return cases
