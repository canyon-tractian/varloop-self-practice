SPEC = '''
interval_stabbing_weight_order_batch(intervals, queries)

You are given n weighted intervals and m query points. Each interval is a list [left, right, weight] with left <= right and weight an integer. Each query is an integer point. An interval stabs a query when left <= query <= right.

For every query, in the same order as queries, return a tuple (count, total_weight, max_weight, min_weight):
- count: number of intervals stabbing the query;
- total_weight: sum of the weights of those intervals;
- max_weight: largest weight among those intervals, or None if count == 0;
- min_weight: smallest weight among those intervals, or None if count == 0.

Return a list of m tuples.

Rules:
- arguments and return values are plain Python literals;
- intervals and queries may be empty;
- queries may repeat; intervals may have equal endpoints or equal weights;
- weights may be negative;
- coordinates and weights fit in 64-bit signed integers;
- the solution must handle the largest sizes in about one second.

Limits:
- 0 <= n, m <= 100000;
- left, right, and query coordinates are integers;
- weights are integers.

Worked example:
intervals = [[1, 5, 10], [2, 4, 20], [3, 7, 30]]
queries = [3, 6, 9]
returns [(3, 60, 30, 10), (1, 30, 30, 30), (0, 0, None, None)]
'''

ENTRY = "interval_stabbing_weight_order_batch"

def brute(intervals, queries):
    answers = []
    for q in queries:
        weights = [iv[2] for iv in intervals if iv[0] <= q <= iv[1]]
        if not weights:
            answers.append((0, 0, None, None))
        else:
            answers.append((len(weights), sum(weights), max(weights), min(weights)))
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([], [1, 2]),
        ([[1, 1, 5]], [1]),
        ([[1, 1, 5]], [0, 2]),
        ([[1, 10, 5]], [5]),
        ([[1, 10, 5], [1, 10, 7]], [5]),
        ([[1, 10, 5], [1, 10, 5]], [5]),
        ([[1, 10, 5], [2, 3, 9]], [2]),
        ([[1, 10, 5], [2, 3, 9]], [4]),
        ([[5, 5, 100]], [5]),
        ([[5, 5, 100]], [4, 6]),
        ([[1, 3, 1], [2, 4, 2], [3, 5, 3]], [2, 3, 4]),
        ([[1, 100, 1], [50, 60, 1000]], [55]),
        ([[1, 100, 1], [50, 60, 1000]], [10]),
        ([[1, 100, 1], [50, 60, 1000]], [70]),
        ([[1, 10, -5], [1, 10, -10]], [5]),
        ([[1, 10, 0]], [5]),
        ([[1, 10, 5]], [5, 5, 5]),
        ([[1, 10, 5], [1, 10, 6]], [5, 5]),
        ([[1, 10, 5]], [1, 10, 0, 11]),
        ([[1, 10, 5]], [1, 10]),
        ([[1, 10, 5]], [0, 11]),
        ([[1, 10, 5], [2, 9, 7], [3, 8, 9]], [5]),
        ([[1, 10, 5], [2, 9, 7], [3, 8, 9]], [1, 10]),
        ([[1, 10, 5], [2, 9, 7], [3, 8, 9]], [2, 9]),
        ([[1, 10, 5], [2, 9, 7], [3, 8, 9]], [3, 8]),
        ([[1, 10, 5], [2, 9, 7], [3, 8, 9]], [4, 6]),
    ]
    for _ in range(6):
        intervals = []
        for _ in range(rng.randint(0, 4)):
            l = rng.randint(0, 10)
            r = l + rng.randint(0, 10)
            intervals.append([l, r, rng.randint(-20, 20)])
        queries = [rng.randint(-2, 15) for _ in range(rng.randint(0, 4))]
        cases.append((intervals, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        intervals = []
        for _ in range(100000):
            l = rng.randint(0, 200000)
            r = l + rng.randint(0, 50000)
            w = rng.randint(-10**9, 10**9)
            intervals.append([l, r, w])
        queries = [rng.randint(0, 250000) for _ in range(100000)]
        cases.append((intervals, queries))
    return cases
