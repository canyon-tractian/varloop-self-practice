SPEC = '''
matrix_interval_convex_partition(cost, k)

You are given a square cost matrix `cost` of nonnegative integers and an integer `k`.
Rows are indexed from 0 to n-1, where n = len(cost).
Partition the rows into exactly `k` nonempty contiguous intervals.
An interval is represented as [start, end], inclusive and 0-based.
The objective is the sum of `cost[i][j]` over every unordered pair of rows i < j that lie in different intervals.
Return a tuple `(minimum_cost, intervals)`, where `intervals` is the list of intervals for the optimal partition.
If several partitions attain the same minimum cost, return the lexicographically smallest list of intervals.
The empty input is allowed: `cost == []` and `k == 0` returns `(0, [])`.
Otherwise `1 <= k <= n`.

Input size limits: `0 <= n <= 160`, `0 <= k <= 6`, and cost entries are nonnegative integers.
The largest cases must be solved in about a second.

Worked example:
cost = [
    [0, 5, 9, 9],
    [5, 0, 1, 8],
    [9, 1, 0, 2],
    [9, 8, 2, 0],
]
k = 2
returns (19, [[0, 2], [3, 3]])
'''

ENTRY = "matrix_interval_convex_partition"


def brute(cost, k):
    n = len(cost)
    if n == 0:
        if k != 0:
            raise ValueError("k must be 0 for empty input")
        return (0, [])
    if k < 1 or k > n:
        raise ValueError("k must satisfy 1 <= k <= n")

    best_cost = None
    best_intervals = None
    intervals = []

    def objective(parts):
        owner = [-1] * n
        for idx, (left, right) in enumerate(parts):
            for row in range(left, right + 1):
                owner[row] = idx
        total = 0
        for i in range(n):
            for j in range(i + 1, n):
                if owner[i] != owner[j]:
                    total += cost[i][j]
        return total

    def rec(start, parts_left):
        nonlocal best_cost, best_intervals
        if parts_left == 1:
            intervals.append([start, n - 1])
            value = objective(intervals)
            if best_cost is None or value < best_cost or (value == best_cost and intervals < best_intervals):
                best_cost = value
                best_intervals = [list(interval) for interval in intervals]
            intervals.pop()
            return
        # Leave at least parts_left - 1 rows after the current interval.
        for end in range(start, n - (parts_left - 1)):
            intervals.append([start, end])
            rec(end + 1, parts_left - 1)
            intervals.pop()

    rec(0, k)
    return (best_cost, best_intervals)


def gen_small(rng):
    cases = [
        ([], 0),
        ([[0]], 1),
        ([[0, 7], [7, 0]], 1),
        ([[0, 7], [7, 0]], 2),
        ([[0, 0, 0], [0, 0, 0], [0, 0, 0]], 2),
        ([[0, 1, 1, 1], [1, 0, 1, 1], [1, 1, 0, 1], [1, 1, 1, 0]], 2),
        ([[0, 10, 0, 10], [10, 0, 10, 0], [0, 10, 0, 10], [10, 0, 10, 0]], 2),
        ([[5, 1, 9], [1, 5, 1], [9, 1, 5]], 2),
        ([[0, 2, 4, 6], [2, 0, 2, 4], [4, 2, 0, 2], [6, 4, 2, 0]], 3),
        ([[0, 1, 2, 3, 4], [1, 0, 1, 2, 3], [2, 1, 0, 1, 2], [3, 2, 1, 0, 1], [4, 3, 2, 1, 0]], 2),
        ([[0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0]], 3),
    ]
    for _ in range(22):
        n = rng.randint(1, 6)
        k = rng.randint(1, n)
        cost = [[rng.randint(0, 5) for _ in range(n)] for _ in range(n)]
        cases.append((cost, k))
    return cases


def gen_large(rng):
    cases = []
    for n, k in [(160, 6), (160, 5), (160, 6)]:
        cost = [[rng.randint(0, 20) for _ in range(n)] for _ in range(n)]
        cases.append((cost, k))
    return cases
