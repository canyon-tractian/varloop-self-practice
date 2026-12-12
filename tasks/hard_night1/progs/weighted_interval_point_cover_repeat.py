import random
import itertools

SPEC = '''
weighted_interval_point_cover_repeat(points, demands)

points is a list of tuples (cost, left, right, capacity).
demands is a list of tuples (left, right, weight).

A point covers a demand interval when the two closed intervals intersect:
left <= demand_right and demand_left <= right.

A selected point may cover at most `capacity` distinct demand intervals.
A point contributes at most one unit to any single demand interval.
Each demand interval must be covered at least `weight` times.
The objective is to choose a minimum-cost set of points satisfying all demands.

Return the minimum total cost as an integer. Return -1 if no choice of points can satisfy all demands.

Input size limits:
- len(points) <= 40
- len(demands) <= 40
- coordinates are integers in [1, 100]
- cost is an integer in [0, 100]
- capacity is an integer in [0, 5]
- weight is an integer in [1, 3]

The solution must handle the largest sizes in about a second.

Worked example:
points = [(10, 1, 5, 1), (20, 3, 7, 1)]
demands = [(2, 4, 1), (4, 6, 1)]
weighted_interval_point_cover_repeat(points, demands) == 30
'''

ENTRY = "weighted_interval_point_cover_repeat"


def brute(points, demands):
    n = len(points)
    m = len(demands)

    can = [[False] * m for _ in range(n)]
    for i, (cost, left, right, capacity) in enumerate(points):
        for j, (dleft, dright, weight) in enumerate(demands):
            if left <= dright and dleft <= right:
                can[i][j] = True

    best = None
    for size in range(n + 1):
        for idxs in itertools.combinations(range(n), size):
            options = []
            for i in idxs:
                capacity = points[i][3]
                candidates = [j for j in range(m) if can[i][j]]
                point_options = []
                for k in range(0, min(capacity, len(candidates)) + 1):
                    for combo in itertools.combinations(candidates, k):
                        point_options.append(combo)
                options.append(point_options)

            for assignment in itertools.product(*options):
                counts = [0] * m
                for combo in assignment:
                    for j in combo:
                        counts[j] += 1
                if all(counts[j] >= demands[j][2] for j in range(m)):
                    total = sum(points[i][0] for i in idxs)
                    if best is None or total < best:
                        best = total

    return -1 if best is None else best


def gen_small(rng):
    cases = [
        ([], []),
        ([], [(1, 2, 1)]),
        ([(5, 1, 2, 1)], []),
        ([(5, 1, 2, 0)], [(1, 2, 1)]),
        ([(5, 1, 2, 1)], [(1, 2, 1)]),
        ([(5, 1, 2, 1)], [(1, 2, 2)]),
        ([(5, 1, 2, 1), (7, 1, 2, 1)], [(1, 2, 2)]),
        ([(5, 1, 2, 1), (7, 1, 2, 1)], [(1, 2, 1)]),
        ([(5, 1, 2, 1), (5, 3, 4, 1)], [(1, 4, 1)]),
        ([(5, 1, 2, 1)], [(3, 4, 1)]),
        ([(5, 1, 2, 1)], [(2, 3, 1)]),
        ([(5, 1, 10, 1)], [(3, 4, 1)]),
        ([(5, 3, 4, 1)], [(1, 10, 1)]),
        ([(5, 1, 10, 1)], [(1, 2, 1), (3, 4, 1)]),
        ([(5, 1, 10, 1), (7, 1, 10, 1)], [(1, 2, 1), (3, 4, 1)]),
        ([(5, 1, 10, 1), (7, 1, 10, 1)], [(1, 2, 2)]),
        ([(5, 1, 10, 2)], [(1, 2, 2)]),
        ([(1, 1, 10, 1), (2, 1, 10, 1), (3, 1, 10, 1)], [(1, 2, 3)]),
        ([(0, 1, 2, 1)], [(1, 2, 1)]),
        ([(3, 1, 2, 1), (3, 3, 4, 1), (4, 1, 4, 1)], [(1, 4, 1)]),
        ([(2, 1, 6, 2)], [(1, 2, 1), (3, 4, 1), (5, 6, 1)]),
        ([(9, 1, 2, 1), (8, 2, 3, 1), (7, 3, 4, 1)], [(1, 4, 1)]),
        ([(4, 1, 5, 1), (4, 1, 5, 1)], [(1, 5, 2)]),
        ([(6, 1, 3, 1), (6, 2, 4, 1)], [(1, 4, 2)]),
    ]

    for _ in range(25):
        n = rng.randint(1, 4)
        m = rng.randint(1, 4)
        points = []
        for _ in range(n):
            left = rng.randint(1, 5)
            right = left + rng.randint(0, 3)
            points.append((rng.randint(0, 5), left, right, rng.randint(0, 2)))
        demands = []
        for _ in range(m):
            left = rng.randint(1, 5)
            right = left + rng.randint(0, 3)
            demands.append((left, right, rng.randint(1, 2)))
        cases.append((points, demands))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        points = []
        for _ in range(40):
            left = rng.randint(1, 80)
            right = left + rng.randint(0, 20)
            points.append((rng.randint(1, 20), left, right, rng.randint(1, 3)))
        demands = []
        for _ in range(40):
            left = rng.randint(1, 80)
            right = left + rng.randint(0, 20)
            demands.append((left, right, rng.randint(1, 2)))
        cases.append((points, demands))
    return cases
