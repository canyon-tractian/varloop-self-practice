import random
import itertools

SPEC = '''
minimum_stabbing_point_cost_with_capacity(points_cost, intervals, capacity)

You are given integer points 0..len(points_cost)-1. Point p has a nonnegative integer cost points_cost[p].
Each interval is an inclusive integer interval [l, r] with 0 <= l <= r <= len(points_cost)-1.
For every interval, choose one integer point p with l <= p <= r. The cost of choosing p for that interval is points_cost[p].
Each point p may be chosen for at most `capacity` intervals.
Return the minimum total cost of choosing a point for every interval, or -1 if no such choice exists.

Rules:
- points_cost is a list of ints.
- intervals is a list of [l, r] lists of ints.
- capacity is an int.
- Return an int.
- Input limits: 0 <= len(points_cost) <= 80, 0 <= len(intervals) <= 140, 0 <= capacity <= 2, 0 <= points_cost[p] <= 100.
- The solution must handle the largest sizes in about one second.

Worked example:
points_cost = [5, 1, 4]
intervals = [[0, 1], [1, 2]]
capacity = 1
Return 5: assign interval [0, 1] to point 1 and interval [1, 2] to point 2, costing 1 + 4 = 5.
'''

ENTRY = "minimum_stabbing_point_cost_with_capacity"


def brute(points_cost, intervals, capacity):
    n = len(points_cost)
    allowed = []
    for l, r in intervals:
        pts = [p for p in range(n) if l <= p <= r]
        if not pts:
            return -1
        allowed.append(pts)

    best = None
    for choice in itertools.product(*allowed):
        counts = [0] * n
        total = 0
        ok = True
        for p in choice:
            counts[p] += 1
            if counts[p] > capacity:
                ok = False
                break
            total += points_cost[p]
        if ok and (best is None or total < best):
            best = total
    return -1 if best is None else best


def gen_small(rng):
    tuples = [
        ([], [], 1),
        ([7], [], 0),
        ([3], [[0, 0]], 1),
        ([3], [[0, 0]], 0),
        ([5, 1], [[0, 1]], 1),
        ([5, 1], [[0, 1]], 2),
        ([2, 2], [[0, 1], [0, 1]], 1),
        ([1, 1], [[0, 1], [0, 1]], 1),
        ([1, 1], [[0, 1], [0, 1]], 2),
        ([10, 1, 10], [[0, 2], [0, 2]], 1),
        ([0, 0], [[0, 1], [0, 1]], 1),
        ([4, 1, 4], [[0, 0], [2, 2]], 1),
        ([4, 1, 4], [[0, 2]], 1),
        ([2, 2, 2], [[0, 2], [0, 2], [0, 2]], 1),
        ([2, 2, 2], [[0, 2], [0, 2], [0, 2]], 2),
        ([5, 5], [[0, 1], [0, 1]], 2),
        ([1, 2, 3], [[0, 0], [1, 1], [2, 2]], 1),
        ([1, 2, 3], [[0, 2], [0, 2]], 1),
    ]
    for _ in range(12):
        n = rng.randint(1, 5)
        m = rng.randint(0, 5)
        cap = rng.randint(0, 2)
        costs = [rng.randint(0, 9) for _ in range(n)]
        intervals = []
        for _ in range(m):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            intervals.append([l, r])
        tuples.append((costs, intervals, cap))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 80
        m = 140
        cap = 2
        costs = [rng.randint(0, 99) for _ in range(n)]
        intervals = [[0, n - 1] for _ in range(m)]
        tuples.append((costs, intervals, cap))
    return tuples
