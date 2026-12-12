import random
import itertools

SPEC = '''
generalized_bottleneck_assignment(cost, column_weights)

You are given a rectangular integer cost matrix `cost` with `n` rows and `m` columns, and an integer list `column_weights` of length `m`.

Define the matched weight of pair `(i, j)` as:

    column_weights[j] - cost[i][j]

A valid assignment assigns every row `i` to exactly one column `j`, and no column is used by more than one row. If `m < n`, no valid assignment exists.

The bottleneck value of an assignment is the minimum matched weight over all assigned pairs.

Return the maximum bottleneck value over all valid assignments. If `n == 0` or `m < n`, return `None`. Otherwise return an integer.

Input limits: `0 <= n, m <= 160`, and all integer values are between `-50` and `50`. The solution must handle the largest sizes in about one second.

Worked example:

    cost = [[1, 2], [3, 4]]
    column_weights = [10, 0]

    matched weights = [[9, -2], [7, -4]]
    assignment row0->col0, row1->col1 has bottleneck min(9, -4) = -4
    assignment row0->col1, row1->col0 has bottleneck min(-2, 7) = -2

    return -2
'''

ENTRY = "generalized_bottleneck_assignment"


def brute(cost, column_weights):
    import itertools
    n = len(cost)
    m = len(column_weights)
    if n == 0 or m < n:
        return None
    best = None
    for perm in itertools.permutations(range(m), n):
        bottleneck = None
        for i in range(n):
            weight = column_weights[perm[i]] - cost[i][perm[i]]
            if bottleneck is None or weight < bottleneck:
                bottleneck = weight
        if best is None or bottleneck > best:
            best = bottleneck
    return best


def gen_small(rng):
    cases = [
        ([], []),
        ([[]], []),
        ([[5]], [3]),
        ([[1, 2], [3, 4]], [10, 0]),
        ([[0, 0], [0, 0]], [5, 5]),
        ([[0, 0], [0, 0]], [5, 1]),
        ([[9, 9], [9, 9]], [0, 0]),
        ([[1, 2], [3, 4], [5, 6]], [10, 0]),
        ([[1, 2, 3]], [7, 8, 9]),
        ([[1, 2, 3]], [10, 0, 0]),
        ([[1, 2], [3, 4]], [0, 0]),
        ([[0, 0], [0, 0]], [-5, -5]),
        ([[2, 2], [2, 2]], [100, -100]),
        ([[1, 2, 3, 4]], [1, 2, 3, 4]),
        ([[5, 1, 4, 2], [3, 6, 1, 7]], [10, 0, 10, 0]),
        ([[1, 2], [3, 4], [5, 6], [7, 8]], [1, 2]),
        ([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]], [0, 0, 0, 0]),
        ([[0, 0, 0], [0, 0, 0], [0, 0, 0]], [1, 2, 3]),
    ]
    for _ in range(12):
        n = rng.randint(1, 3)
        m = rng.randint(1, 3)
        cost = [[rng.randint(-5, 5) for _ in range(m)] for _ in range(n)]
        weights = [rng.randint(-5, 5) for _ in range(m)]
        cases.append((cost, weights))
    return cases


def gen_large(rng):
    cases = []
    for n, m in [(160, 160), (160, 120), (120, 160)]:
        cost = [[rng.randint(-50, 50) for _ in range(m)] for _ in range(n)]
        weights = [rng.randint(-50, 50) for _ in range(m)]
        cases.append((cost, weights))
    return cases
