import itertools

SPEC = '''
fractional_interval_stabbing_cover_min_weight(intervals, demands)

intervals: list of [left, right, cost], where left and right are integers with left <= right, the interval is inclusive, and cost is a positive integer.
demands: list of [point, amount], where point is an integer and amount is a positive integer.

Assign each interval i a fractional weight x_i in [0, 1]. For every demand [p, a], the sum of x_i over all intervals i with left_i <= p <= right_i must be at least a. Minimize sum(cost_i * x_i).

Return a float equal to the minimum total cost, or None if the demands cannot be met. If demands is empty, return 0.0.

Limits: up to 200 intervals and 200 demands. Coordinates are integers with absolute value at most 10^9. Costs are positive integers at most 10^6. Demand amounts are positive integers at most 5. A correct solution must handle the largest sizes in about a second.

Worked example:
intervals = [[0, 2, 15], [0, 1, 10], [1, 2, 10]]
demands = [[0, 1], [2, 1]]
return 15.0
'''

ENTRY = "fractional_interval_stabbing_cover_min_weight"

def brute(intervals, demands):
    n = len(intervals)
    best = None
    for size in range(n + 1):
        for idxs in itertools.combinations(range(n), size):
            cost = sum(intervals[i][2] for i in idxs)
            if best is not None and cost >= best:
                continue
            ok = True
            for p, amount in demands:
                covered = 0
                for i in idxs:
                    left, right, _ = intervals[i]
                    if left <= p <= right:
                        covered += 1
                if covered < amount:
                    ok = False
                    break
            if ok:
                best = cost
    return None if best is None else float(best)

def gen_small(rng):
    return [
        ([], []),
        ([], [[0, 1]]),
        ([[0, 0, 5]], [[0, 1]]),
        ([[0, 0, 5]], [[1, 1]]),
        ([[0, 2, 10]], [[0, 1], [1, 1], [2, 1]]),
        ([[0, 1, 10], [1, 2, 10]], [[0, 1], [2, 1]]),
        ([[0, 2, 15], [0, 1, 10], [1, 2, 10]], [[0, 1], [2, 1]]),
        ([[0, 1, 10], [1, 2, 10], [0, 2, 15]], [[0, 1], [1, 1], [2, 1]]),
        ([[0, 1, 10], [0, 1, 20]], [[0, 2]]),
        ([[0, 1, 10], [0, 1, 10]], [[0, 2]]),
        ([[0, 1, 10], [0, 1, 10], [0, 1, 10]], [[0, 2]]),
        ([[0, 1, 10], [0, 1, 10]], [[0, 3]]),
        ([[0, 1, 7], [0, 1, 7]], [[0, 1]]),
        ([[0, 1, 5], [1, 2, 5]], [[0, 1], [2, 1]]),
        ([[0, 2, 9], [0, 1, 5], [1, 2, 5]], [[0, 1], [2, 1]]),
        ([[0, 2, 9], [0, 1, 5], [1, 2, 5]], [[0, 1], [1, 1], [2, 1]]),
        ([[0, 1, 3], [1, 2, 3], [2, 3, 3]], [[0, 1], [1, 1], [2, 1], [3, 1]]),
        ([[0, 3, 10], [0, 1, 4], [1, 2, 4], [2, 3, 4]], [[0, 1], [1, 1], [2, 1], [3, 1]]),
        ([[0, 3, 12], [0, 1, 4], [1, 2, 4], [2, 3, 4]], [[0, 1], [1, 1], [2, 1], [3, 1]]),
        ([[0, 2, 8], [1, 3, 8]], [[0, 1], [3, 1]]),
        ([[0, 2, 8], [1, 3, 8]], [[0, 1], [2, 1], [3, 1]]),
        ([[0, 1, 100], [1, 2, 100], [0, 2, 1]], [[0, 1], [2, 1]]),
        ([[0, 1, 100], [1, 2, 100], [0, 2, 1]], [[0, 1], [1, 1], [2, 1]]),
        ([[0, 1, 1], [1, 2, 1], [0, 2, 100]], [[0, 1], [2, 1]]),
        ([[0, 1, 1], [1, 2, 1], [0, 2, 100]], [[0, 1], [1, 1], [2, 1]]),
        ([[0, 0, 1], [0, 0, 2]], [[0, 1]]),
        ([[0, 0, 1], [0, 0, 2]], [[0, 2]]),
        ([[0, 0, 1], [0, 0, 2]], [[0, 3]]),
        ([[5, 10, 7], [5, 10, 8]], [[7, 2]]),
        ([[5, 10, 7], [5, 10, 8]], [[7, 3]]),
    ]

def gen_large(rng):
    n = 200
    instances = []
    for _ in range(3):
        intervals = []
        for _ in range(260):
            left = rng.randint(0, n - 1)
            right = rng.randint(left, n - 1)
            intervals.append([left, right, rng.randint(1, 100)])
        covered = [False] * n
        for left, right, _ in intervals:
            for p in range(left, right + 1):
                covered[p] = True
        for p in range(n):
            if not covered[p]:
                intervals.append([p, p, 1000])
        demands = [[p, 1] for p in range(n)]
        instances.append((intervals, demands))
    return instances
