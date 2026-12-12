SPEC = '''interval_overlap_depth_batch_query(intervals, queries, k)

You are given n weighted intervals and m sampled timestamps. Each interval is [left, right, weight], where left and right are integers with left <= right, and weight is an integer. A timestamp t is covered by an interval iff left <= t <= right.

For each query timestamp q in queries, consider the multiset of weights of intervals covering q. If that multiset has at least k elements, the answer is the kth smallest weight, using 1-based indexing. Otherwise the answer is None. Return a list of length len(queries), in the same order as queries.

Limits: 0 <= n <= 120000, 0 <= m <= 120000, 1 <= k <= 200000. left and right are in [-1000000000, 1000000000], and weights are in [0, 1000000000]. All coordinates and weights are integers. The solution must handle the largest inputs in about one second.

Worked example:
intervals = [[1, 10, 5], [2, 30, 3], [5, 15, 7]]
queries = [3, 7, 25]
k = 2
At q = 3, covering weights are {5, 3}; the 2nd smallest is 5.
At q = 7, covering weights are {5, 3, 7}; the 2nd smallest is 5.
At q = 25, only weight 3 is covered; fewer than 2 weights are available, so the answer is None.
Return [5, 5, None].
'''

ENTRY = "interval_overlap_depth_batch_query"

def brute(intervals, queries, k):
    answers = []
    for q in queries:
        weights = [interval[2] for interval in intervals if interval[0] <= q <= interval[1]]
        if len(weights) < k:
            answers.append(None)
        else:
            answers.append(sorted(weights)[k - 1])
    return answers

def gen_small(rng):
    tuples = [
        ([], [], 1),
        ([], [1, 2, 3], 1),
        ([[1, 10, 5]], [], 1),
        ([[1, 10, 5]], [5], 1),
        ([[1, 10, 5]], [5], 2),
        ([[1, 10, 5]], [0], 1),
        ([[1, 10, 5]], [1], 1),
        ([[1, 10, 5]], [10], 1),
        ([[1, 10, 5], [1, 10, 5]], [5], 2),
        ([[1, 10, 5], [1, 10, 7]], [5], 2),
        ([[1, 10, 5], [1, 10, 7]], [5], 3),
        ([[1, 10, 5], [2, 20, 3]], [5], 1),
        ([[1, 10, 5], [2, 20, 3]], [5], 2),
        ([[1, 10, 5], [2, 20, 3]], [15], 1),
        ([[1, 10, 5], [2, 20, 3]], [15], 2),
        ([[-5, -1, 9]], [-3], 1),
        ([[-5, -1, 9]], [0], 1),
        ([[0, 0, 4]], [0], 1),
        ([[0, 0, 4]], [1], 1),
        ([[1, 10, 5], [1, 10, 5], [1, 10, 5]], [5], 3),
        ([[1, 10, 5], [1, 10, 5], [1, 10, 5]], [5], 4),
        ([[1, 10, 5], [2, 30, 3], [5, 15, 7]], [3, 7, 25], 2),
        ([[1, 10, 5], [2, 30, 3], [5, 15, 7]], [3, 7, 25], 1),
        ([[1, 10, 5], [2, 30, 3], [5, 15, 7]], [3, 7, 25], 3),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 4)
        intervals = []
        for _ in range(n):
            left = rng.randint(-5, 5)
            right = left + rng.randint(0, 6)
            weight = rng.randint(0, 10)
            intervals.append([left, right, weight])
        m = rng.randint(0, 5)
        queries = [rng.randint(-6, 12) for _ in range(m)]
        k = rng.randint(1, n + 2)
        tuples.append((intervals, queries, k))
    return tuples

def gen_large(rng):
    n = 120000
    m = 120000

    intervals1 = []
    for _ in range(n):
        left = rng.randint(0, 1000000)
        right = left + rng.randint(0, 50000)
        weight = rng.randint(0, 1000000)
        intervals1.append([left, right, weight])
    queries1 = [rng.randint(0, 1050000) for _ in range(m)]
    tuple1 = (intervals1, queries1, 1)

    intervals2 = []
    for _ in range(n):
        left = rng.randint(0, 1000000)
        right = left + rng.randint(0, 50000)
        weight = rng.randint(0, 1000000)
        intervals2.append([left, right, weight])
    queries2 = [rng.randint(0, 1050000) for _ in range(m)]
    tuple2 = (intervals2, queries2, n // 2)

    intervals3 = [[0, 1000000000, rng.randint(0, 1000000000)] for _ in range(n)]
    queries3 = [rng.randint(0, 1000000000) for _ in range(m)]
    tuple3 = (intervals3, queries3, n)

    return [tuple1, tuple2, tuple3]
