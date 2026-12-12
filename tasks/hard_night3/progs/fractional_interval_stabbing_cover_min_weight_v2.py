import random
import itertools

SPEC = '''
fractional_interval_stabbing_cover_min_weight_v2(intervals, points, base_costs)

You are given:
- intervals: a list of [l, r, w], where l and r are integers with l <= r and w is a positive integer. The interval is inclusive on the integer line.
- points: a list of distinct integer stabber coordinates.
- base_costs: a list of nonnegative integers, one cost per point.

Each point i may be assigned a fractional stabber weight x_i in {0, 1/2, 1}.
For every interval [l, r, w], the sum of x_i over all points p with l <= p <= r must be at least w.
The cost of an assignment is:

    sum_i base_costs[i] * x_i
    + sum_{i < j} (points[i] xor points[j]) * min(x_i, x_j)

where xor is bitwise xor of nonnegative integers.

Return the minimum possible cost as a float, or None if no assignment satisfies all interval constraints.

Limits: 1 <= len(intervals) <= 60, 1 <= len(points) <= 18, coordinates are integers from 0 to 1000000, w is 1 or 2, and base_costs are integers from 0 to 100. A correct solution must handle the largest cases in about one second.

Worked example:
intervals = [[1, 2, 1]]
points = [1, 2]
base_costs = [5, 7]

The best assignment uses only point 1 with weight 1: cost 5. Return 5.0.
'''

ENTRY = "fractional_interval_stabbing_cover_min_weight_v2"


def brute(intervals, points, base_costs):
    n = len(points)
    best = None
    weights = (0.0, 0.5, 1.0)
    for combo in itertools.product(weights, repeat=n):
        ok = True
        for l, r, w in intervals:
            total = 0.0
            for p, x in zip(points, combo):
                if l <= p <= r:
                    total += x
            if total < w:
                ok = False
                break
        if not ok:
            continue
        cost = 0.0
        for c, x in zip(base_costs, combo):
            cost += c * x
        for i in range(n):
            xi = combo[i]
            if xi == 0.0:
                continue
            for j in range(i + 1, n):
                xj = combo[j]
                if xj == 0.0:
                    continue
                cost += (points[i] ^ points[j]) * min(xi, xj)
        if best is None or cost < best:
            best = cost
    return best


def gen_small(rng):
    cases = [
        ([], [], []),
        ([], [5], [10]),
        ([[1, 2, 1]], [1], [5]),
        ([[1, 2, 2]], [1, 2], [1, 1]),
        ([[1, 2, 1]], [1, 2], [10, 10]),
        ([[1, 2, 1]], [1, 2], [5, 7]),
        ([[1, 2, 1]], [1, 2], [5, 5]),
        ([[1, 2, 1]], [3], [5]),
        ([[1, 2, 1]], [1, 2], [0, 0]),
        ([[1, 2, 1]], [1, 2], [1, 1]),
        ([[1, 2, 1]], [1, 2], [1, 2]),
        ([[1, 2, 2]], [1, 2], [1, 1]),
        ([[1, 2, 1]], [1, 2, 3], [2, 2, 2]),
        ([[1, 2, 1]], [1, 2, 3], [2, 2, 0]),
        ([[1, 2, 1]], [1, 2, 3], [0, 2, 2]),
        ([[1, 2, 1]], [1, 2, 3], [2, 0, 2]),
        ([[1, 2, 1]], [1, 2, 3], [3, 2, 1]),
        ([[1, 2, 1], [1, 2, 1]], [1, 2], [4, 4]),
        ([[1, 2, 1], [2, 3, 1]], [1, 2, 3], [1, 1, 1]),
        ([[1, 2, 1]], [1, 2, 3, 4], [1, 2, 3, 4]),
    ]
    for _ in range(20):
        n = rng.randint(0, 4)
        points = sorted(rng.sample(range(0, 6), n))
        intervals = []
        for _ in range(rng.randint(0, 3)):
            l = rng.randint(0, 5)
            r = rng.randint(l, 5)
            w = rng.randint(1, 2)
            intervals.append([l, r, w])
        base = [rng.randint(0, 5) for _ in points]
        cases.append((intervals, points, base))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        points = list(range(18))
        intervals = []
        for _ in range(60):
            l = rng.randint(0, 17)
            r = rng.randint(l, 17)
            intervals.append([l, r, 1])
        base = [rng.randint(0, 20) for _ in points]
        cases.append((intervals, points, base))
    return cases
