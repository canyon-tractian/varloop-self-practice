SPEC = '''
Greedy interval covering with divisible weights.

Signature:
greedy_interval_covering_with_divisible_weights(points, intervals, bucket_min, bucket_limit)

Input:
- points: a list of distinct sorted integers. Length n <= 2000.
- intervals: a list of tuples (left, right, weight, bucket). Length m <= 2201.
  - left <= right.
  - weight is a positive integer.
  - bucket is an integer with 0 <= bucket < B.
- bucket_min: a list of B positive integers.
- bucket_limit: a list of B nonnegative integers.
- B <= 2.

An interval covers a point p iff left <= p <= right.

The cost of an interval is the smallest positive divisor d of weight such that d >= bucket_min[bucket]. If no such divisor exists, the interval cannot be chosen.

Choose a subset of intervals such that:
- every point in points is covered by at least one chosen interval;
- for every bucket b, the number of chosen intervals with bucket b is at most bucket_limit[b].

Minimize the sum of chosen interval costs. Among all feasible selections with minimal total cost, choose the one with minimal number of intervals; among those, choose the lexicographically smallest sorted list of 0-based interval indices.

Return a tuple (total_cost, chosen_indices), where chosen_indices is a sorted list of 0-based indices into intervals. Return None if no feasible selection exists.

Input size limits: n <= 2000, m <= 2201, B <= 2, weight <= 1000000, bucket_min <= 1000000, bucket_limit <= m. The solution must handle the largest sizes in about a second.

Worked example:
points = [10, 20, 30]
intervals = [(10, 20, 6, 0), (20, 30, 4, 1), (10, 30, 2, 0)]
bucket_min = [3, 3]
bucket_limit = [1, 1]

Costs: interval 0 has weight 6 and bucket 0, so its smallest divisor >= 3 is 3. Interval 1 has weight 4 and bucket 1, so its smallest divisor >= 3 is 4. Interval 2 has weight 2 and bucket 0, so no divisor >= 3 exists and it cannot be chosen.

The feasible minimum is to choose intervals 0 and 1, covering all points, with total cost 3 + 4 = 7.

Return: (7, [0, 1])
'''

ENTRY = "greedy_interval_covering_with_divisible_weights"


def brute(points, intervals, bucket_min, bucket_limit):
    m = len(intervals)
    B = len(bucket_min)
    costs = []
    for interval in intervals:
        left, right, weight, bucket = interval
        chosen_cost = None
        for d in range(1, weight + 1):
            if weight % d == 0 and d >= bucket_min[bucket]:
                chosen_cost = d
                break
        costs.append(chosen_cost)

    best = None
    for mask in range(1, 1 << m):
        chosen = [i for i in range(m) if (mask >> i) & 1]
        if any(costs[i] is None for i in chosen):
            continue
        counts = [0] * B
        for i in chosen:
            counts[intervals[i][3]] += 1
        if any(counts[b] > bucket_limit[b] for b in range(B)):
            continue
        covered = set()
        for i in chosen:
            left, right, weight, bucket = intervals[i]
            for p in points:
                if left <= p <= right:
                    covered.add(p)
        if covered != set(points):
            continue
        total = sum(costs[i] for i in chosen)
        key = (total, len(chosen), tuple(chosen))
        if best is None or key < best[0]:
            best = (key, tuple(chosen))

    if best is None:
        return None
    return (best[0][0], list(best[1]))


def gen_small(rng):
    cases = []
    cases.append(([], [], [], []))
    cases.append(([5], [], [1], [1]))
    cases.append(([5], [(5, 5, 4, 0)], [1], [1]))
    cases.append(([5], [(5, 5, 2, 0)], [3], [1]))
    cases.append(([1, 2], [(1, 2, 6, 0)], [3], [1]))
    cases.append(([1, 2], [(1, 1, 6, 0), (2, 2, 4, 1)], [3, 3], [1, 1]))
    cases.append(([1, 2], [(1, 2, 6, 0), (1, 2, 6, 1)], [3, 3], [1, 1]))
    cases.append(([1, 2], [(1, 1, 6, 0), (2, 2, 6, 0)], [3], [1]))
    cases.append(([1, 2], [(1, 1, 6, 0), (2, 2, 6, 0)], [3], [2]))
    cases.append(([7], [(7, 7, 5, 0)], [5], [1]))
    cases.append(([7], [(7, 7, 5, 0)], [4], [1]))
    cases.append(([3], [(3, 3, 100, 0)], [1], [1]))
    cases.append(([9], [(9, 9, 97, 0)], [97], [1]))
    cases.append(([9], [(9, 9, 10, 0)], [11], [1]))
    cases.append(([1, 2, 3], [(1, 2, 6, 0), (2, 3, 6, 1), (1, 3, 6, 2)], [3, 3, 3], [1, 1, 1]))
    cases.append(([1, 2, 3], [(1, 2, 6, 0), (2, 3, 6, 1), (1, 3, 2, 2)], [3, 3, 3], [1, 1, 1]))
    cases.append(([1, 2], [(1, 2, 6, 0), (1, 2, 6, 0)], [3], [2]))
    cases.append(([1, 2], [(1, 2, 6, 0), (1, 2, 6, 1)], [3, 3], [1, 1]))

    for _ in range(15):
        n = rng.randint(0, 4)
        points = list(range(1, n + 1))
        m = rng.randint(0, 5)
        B = rng.randint(1, 2)
        intervals = []
        for _ in range(m):
            left = rng.randint(0, n + 1)
            right = rng.randint(0, n + 1)
            if left > right:
                left, right = right, left
            weight = rng.choice([1, 2, 3, 4, 6, 9, 10, 12])
            bucket = rng.randint(0, B - 1)
            intervals.append((left, right, weight, bucket))
        bucket_min = [rng.randint(1, 4) for _ in range(B)]
        bucket_limit = [rng.randint(0, 2) for _ in range(B)]
        cases.append((points, intervals, bucket_min, bucket_limit))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        points = list(range(1, n + 1))
        B = 2
        intervals = [(1, n, 1, 0)]
        for _ in range(2200):
            left = rng.randint(1, n)
            right = rng.randint(left, n)
            weight = rng.choice([1, 2, 3, 4, 6, 9, 12, 15, 18, 20])
            bucket = rng.randint(0, B - 1)
            intervals.append((left, right, weight, bucket))
        bucket_min = [1, 2]
        bucket_limit = [1, 1]
        cases.append((points, intervals, bucket_min, bucket_limit))
    return cases
