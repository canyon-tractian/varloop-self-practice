SPEC = """minimum_label_xor_domination(weights, labels, blocked) -> int

You are given an m by n grid. weights[i][j] is a nonnegative integer weight. labels[i][j] is a 6-bit xor label, so 0 <= labels[i][j] <= 63. blocked[i][j] is 1 if cell (i, j) is blocked, otherwise 0.

A path starts at (0, 0), ends at (m - 1, n - 1), moves only down or right, and never enters a blocked cell. The domination label L is an integer with 0 <= L <= 63. The cost of a path under label L is the sum of weights of cells on the path for which labels[i][j] ^ L != 0.

Return the minimum cost over all feasible paths and all L in [0, 63]. Return -1 if there is no feasible path.

Input limits: 1 <= m, n <= 100. weights are nonnegative integers up to 10^9. labels are 0..63. blocked is 0/1. A solution must handle the largest inputs in about one second.

Worked example:
weights = [[1, 2], [3, 4]]
labels  = [[0, 1], [1, 0]]
blocked = [[0, 0], [0, 0]]
The two feasible paths have costs 2 and 3 when L = 0, and no better L exists, so the return value is 2.
"""

ENTRY = "minimum_label_xor_domination"


def brute(weights, labels, blocked):
    m = len(weights)
    n = len(weights[0]) if m else 0
    if m == 0 or n == 0:
        return -1
    if blocked[0][0] or blocked[m - 1][n - 1]:
        return -1

    best = None
    path = [(0, 0)]

    def dfs(i, j):
        nonlocal best
        if i == m - 1 and j == n - 1:
            for L in range(64):
                cost = 0
                for ii, jj in path:
                    if (labels[ii][jj] ^ L) != 0:
                        cost += weights[ii][jj]
                if best is None or cost < best:
                    best = cost
            return
        for di, dj in ((1, 0), (0, 1)):
            ni, nj = i + di, j + dj
            if ni < m and nj < n and not blocked[ni][nj]:
                path.append((ni, nj))
                dfs(ni, nj)
                path.pop()

    dfs(0, 0)
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        ([], [], []),
        ([[7]], [[5]], [[0]]),
        ([[7]], [[5]], [[1]]),
        ([[1, 2, 3]], [[0, 0, 0]], [[0, 0, 0]]),
        ([[1, 2, 3]], [[0, 0, 0]], [[0, 1, 0]]),
        ([[1, 2], [3, 4]], [[0, 1], [1, 0]], [[0, 0], [0, 0]]),
        ([[1, 2], [3, 4]], [[0, 1], [1, 0]], [[1, 0], [0, 0]]),
        ([[1, 2], [3, 4]], [[0, 1], [1, 0]], [[0, 0], [0, 1]]),
        ([[1, 2], [3, 4]], [[0, 1], [1, 0]], [[0, 1], [1, 0]]),
        ([[1, 1], [1, 1]], [[0, 0], [0, 0]], [[0, 0], [0, 0]]),
        ([[5, 6, 7], [8, 9, 10], [11, 12, 13]], [[0, 1, 0], [1, 0, 1], [0, 1, 0]], [[0, 0, 0], [0, 1, 0], [0, 0, 0]]),
        ([[5, 6], [7, 8]], [[2, 2], [2, 2]], [[0, 0], [0, 0]]),
        ([[10 ** 9, 0], [0, 10 ** 9]], [[0, 1], [1, 0]], [[0, 0], [0, 0]]),
        ([[1, 2], [3, 4]], [[63, 63], [63, 63]], [[0, 0], [0, 0]]),
        ([[9]], [[63]], [[0]]),
    ]
    for _ in range(20):
        m = rng.randint(1, 3)
        n = rng.randint(1, 3)
        weights = [[rng.randint(0, 20) for _ in range(n)] for _ in range(m)]
        labels = [[rng.randint(0, 3) for _ in range(n)] for _ in range(m)]
        blocked = [[1 if rng.random() < 0.15 else 0 for _ in range(n)] for _ in range(m)]
        blocked[0][0] = 0
        blocked[m - 1][n - 1] = 0
        cases.append((weights, labels, blocked))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        m = 100
        n = 100
        weights = [[rng.randint(0, 1000) for _ in range(n)] for _ in range(m)]
        labels = [[rng.randint(0, 63) for _ in range(n)] for _ in range(m)]
        blocked = [[1 if rng.random() < 0.02 else 0 for _ in range(n)] for _ in range(m)]
        blocked[0][0] = 0
        blocked[m - 1][n - 1] = 0
        cases.append((weights, labels, blocked))
    return cases
