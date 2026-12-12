import random

SPEC = '''
kth_minimum_edge_cut_in_grid_graph(m, n, h_weights, v_weights, k)

Grid graph vertices are (i, j) for 0 <= i < m and 0 <= j < n.
h_weights is a list of m rows, each of length n - 1; h_weights[i][j] is the weight of the horizontal edge between (i, j) and (i, j + 1).
v_weights is a list of m - 1 rows, each of length n; v_weights[i][j] is the weight of the vertical edge between (i, j) and (i + 1, j).
All weights are nonnegative integers.

A cut is a path from (0, 0) to (m - 1, n - 1) that moves only right or down. The cut value is the sum of the weights of the edges traversed.
Return the kth smallest cut value among all such paths. If there are fewer than k paths, return -1.
k is a positive integer.

Input limits: 1 <= m, n <= 120, 1 <= k <= 50, and 0 <= weight <= 10^9. A correct solution must handle the largest inputs in about a second.

Worked example:
kth_minimum_edge_cut_in_grid_graph(2, 2, [[1], [3]], [[5, 6]], 2)
returns 8.
The two paths have values 1 + 6 = 7 and 5 + 3 = 8, so the second smallest value is 8.
'''

ENTRY = "kth_minimum_edge_cut_in_grid_graph"

def brute(m, n, h_weights, v_weights, k):
    values = []

    def rec(i, j, total):
        if i == m - 1 and j == n - 1:
            values.append(total)
            return
        if j + 1 < n:
            rec(i, j + 1, total + h_weights[i][j])
        if i + 1 < m:
            rec(i + 1, j, total + v_weights[i][j])

    rec(0, 0, 0)
    values.sort()
    if k < 1 or k > len(values):
        return -1
    return values[k - 1]

def gen_small(rng):
    cases = [
        (1, 1, [[]], [], 1),
        (1, 1, [[]], [], 2),
        (1, 2, [[5]], [], 1),
        (1, 2, [[5]], [], 2),
        (2, 1, [[], []], [[7]], 1),
        (2, 1, [[], []], [[7]], 2),
        (2, 2, [[1], [3]], [[5, 6]], 1),
        (2, 2, [[1], [3]], [[5, 6]], 2),
        (2, 2, [[1], [3]], [[5, 6]], 3),
        (2, 2, [[0], [0]], [[0, 0]], 1),
        (2, 2, [[0], [0]], [[0, 0]], 2),
        (3, 3, [[1, 2], [3, 4], [5, 6]], [[7, 8], [9, 10]], 1),
        (3, 3, [[1, 2], [3, 4], [5, 6]], [[7, 8], [9, 10]], 6),
        (3, 3, [[1, 2], [3, 4], [5, 6]], [[7, 8], [9, 10]], 7),
        (4, 2, [[1], [2], [3], [4]], [[5, 6], [7, 8], [9, 10]], 1),
        (4, 2, [[1], [2], [3], [4]], [[5, 6], [7, 8], [9, 10]], 4),
        (4, 2, [[1], [2], [3], [4]], [[5, 6], [7, 8], [9, 10]], 5),
    ]
    for _ in range(13):
        m = rng.randint(1, 3)
        n = rng.randint(1, 3)
        h = [[rng.randint(0, 9) for _ in range(n - 1)] for _ in range(m)]
        v = [[rng.randint(0, 9) for _ in range(n)] for _ in range(m - 1)]
        k = rng.randint(1, 6)
        cases.append((m, n, h, v, k))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        m = 120
        n = 120
        h = [[rng.randint(0, 10 ** 9) for _ in range(n - 1)] for _ in range(m)]
        v = [[rng.randint(0, 10 ** 9) for _ in range(n)] for _ in range(m - 1)]
        k = 50
        cases.append((m, n, h, v, k))
    return cases
