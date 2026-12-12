SPEC = '''
weighted_interval_stabbing_min_points(intervals, point_weights)

You are given a list of intervals and a list of point weights. The candidate test points are the right endpoints of the intervals: for interval i = [l_i, r_i], the candidate point is r_i and its weight is point_weights[i].

A chosen candidate point p stabs interval j = [l_j, r_j] exactly when l_j <= p <= r_j. Choose a subset of candidate points so that every interval is stabbed by at least one chosen point. Minimize the sum of the chosen point weights.

Return the minimum possible total weight as an integer.

Rules:
- intervals is a list of [l, r] with integer l <= r.
- point_weights has the same length as intervals and contains nonnegative integers.
- All candidate points are right endpoints of intervals.
- The answer is always achievable by choosing all candidate points.
- Input size limits: up to 80 intervals; coordinates and weights are at most 10^9. A correct solution must handle the largest sizes in about a second.

Worked example:
intervals = [[1, 2], [2, 3], [3, 4]]
point_weights = [4, 5, 6]
The candidate points are 2, 3, and 4. Choosing points 2 and 4 stabs all three intervals: point 2 stabs [1, 2] and [2, 3], and point 4 stabs [3, 4] and [4, 5]. The total weight is 4 + 5 = 9.
Return 9.
'''

ENTRY = "weighted_interval_stabbing_min_points"

def brute(intervals, point_weights):
    n = len(intervals)
    if n == 0:
        return 0
    right = [intervals[i][1] for i in range(n)]
    best = None
    for mask in range(1, 1 << n):
        weight = 0
        chosen = []
        for i in range(n):
            if (mask >> i) & 1:
                weight += point_weights[i]
                chosen.append(right[i])
        ok = True
        for l, r in intervals:
            if not any(l <= p <= r for p in chosen):
                ok = False
                break
        if ok and (best is None or weight < best):
            best = weight
    return best

def gen_small(rng):
    cases = [
        ([], []),
        ([[5, 5]], [3]),
        ([[1, 10]], [7]),
        ([[1, 2], [2, 3], [3, 4]], [4, 5, 6]),
        ([[1, 2], [1, 2]], [1, 2]),
        ([[1, 3], [2, 4], [3, 5]], [1, 1, 1]),
        ([[1, 5], [2, 3], [4, 6]], [10, 1, 10]),
        ([[1, 2], [3, 4], [5, 6]], [1, 1, 1]),
        ([[1, 4], [2, 3], [3, 4]], [5, 1, 5]),
        ([[1, 1], [1, 1]], [0, 0]),
        ([[0, 10], [5, 15]], [2, 3]),
        ([[1, 10], [1, 10], [1, 10]], [5, 1, 9]),
        ([[1, 2], [2, 2], [2, 3]], [1, 1, 1]),
        ([[1, 3], [2, 4], [3, 5], [4, 6]], [1, 2, 3, 4]),
        ([[1, 2], [1, 2], [1, 2]], [3, 2, 1]),
        ([[1, 5], [1, 5], [1, 5]], [0, 0, 0]),
        ([[1, 1], [2, 2], [3, 3]], [9, 8, 7]),
        ([[1, 4], [1, 4], [1, 4]], [1, 2, 3]),
        ([[1, 2], [2, 4], [3, 5]], [2, 3, 4]),
        ([[1, 3], [2, 4], [3, 5], [4, 6]], [4, 3, 2, 1]),
        ([[1, 2], [2, 3], [3, 4], [4, 5]], [1, 2, 3, 4]),
        ([[1, 3], [2, 3], [3, 3]], [1, 2, 3]),
        ([[1, 2], [1, 3], [1, 4]], [1, 2, 3]),
        ([[1, 4], [2, 3], [3, 4], [4, 5]], [1, 2, 3, 4]),
        ([[1, 2], [2, 3], [3, 4], [4, 5], [5, 6]], [1, 1, 1, 1, 1]),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 20)
            r = l + rng.randint(0, 5)
            intervals.append([l, r])
        weights = [rng.randint(0, 5) for _ in range(n)]
        cases.append((intervals, weights))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 80
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 999000)
            r = l + rng.randint(0, 1000)
            intervals.append([l, r])
        weights = [rng.randint(0, 10 ** 9) for _ in range(n)]
        cases.append((intervals, weights))
    return cases
