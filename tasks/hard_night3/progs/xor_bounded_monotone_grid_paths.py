SPEC = '''
xor_bounded_monotone_grid_paths(n, m, right_labels, down_labels, budget)

Count monotone paths from grid point (0, 0) to grid point (n, m). A path uses only right moves (i, j) -> (i, j + 1) and down moves (i, j) -> (i + 1, j).

right_labels has shape (n + 1) by m: right_labels[i][j] is the label of the right edge from (i, j) to (i, j + 1).
down_labels has shape n by (m + 1): down_labels[i][j] is the label of the down edge from (i, j) to (i + 1, j).
Every label is a positive power of two. The XOR of the labels on a path is the XOR of the labels of its edges; the empty path has XOR 0.

Return the number of monotone paths whose edge-label XOR is at most budget, modulo 1000000007.

Input size limits: 0 <= n, m <= 80, 0 <= budget <= 255, and labels are powers of two up to 128. The solution must handle the largest sizes in about a second.

Worked example: n = 1, m = 1, right_labels = [[1]], down_labels = [[2]], budget = 3.
There are two paths: right then down, with XOR 1 ^ 2 = 3; and down then right, with XOR 2 ^ 1 = 3. Both are at most 3, so the return value is 2.
'''

ENTRY = "xor_bounded_monotone_grid_paths"


def brute(n, m, right_labels, down_labels, budget):
    MOD = 1000000007
    count = 0

    def rec(i, j, x):
        nonlocal count
        if i == n and j == m:
            if x <= budget:
                count += 1
            return
        if j < m:
            rec(i, j + 1, x ^ right_labels[i][j])
        if i < n:
            rec(i + 1, j, x ^ down_labels[i][j])

    rec(0, 0, 0)
    return count % MOD


def gen_small(rng):
    cases = [
        (0, 0, [], [], 0),
        (0, 0, [], [], 255),
        (0, 1, [[1]], [], 0),
        (0, 1, [[1]], [], 1),
        (0, 1, [[2]], [], 1),
        (1, 0, [[], []], [[1]], 0),
        (1, 0, [[], []], [[1]], 1),
        (1, 0, [[], []], [[2]], 1),
        (1, 1, [[1]], [[2]], 3),
        (1, 1, [[1]], [[2]], 2),
        (1, 1, [[1]], [[1]], 0),
        (1, 1, [[1]], [[1]], 1),
        (2, 2, [[1, 2], [4, 8], [1, 2]], [[2, 4], [8, 1]], 7),
        (2, 2, [[1, 2], [4, 8], [1, 2]], [[2, 4], [8, 1]], 0),
        (2, 2, [[1, 2], [4, 8], [1, 2]], [[2, 4], [8, 1]], 15),
        (1, 2, [[1, 2]], [[4, 8]], 6),
        (2, 1, [[1], [2], [4]], [[8], [1]], 9),
        (3, 0, [[], [], [], []], [[1], [2], [4]], 7),
        (0, 3, [[1, 2, 4]], [], 7),
        (2, 1, [[1], [2], [4]], [[1, 2], [4, 8]], 3),
    ]

    while len(cases) < 30:
        n = rng.randint(0, 2)
        m = rng.randint(0, 2)
        budget = rng.randint(0, 7)
        labels = [1, 2, 4, 8]
        right_labels = [[rng.choice(labels) for _ in range(m)] for _ in range(n + 1)]
        down_labels = [[rng.choice(labels) for _ in range(m + 1)] for _ in range(n)]
        cases.append((n, m, right_labels, down_labels, budget))

    return cases


def gen_large(rng):
    labels = [1, 2, 4, 8, 16, 32, 64, 128]
    cases = []
    for _ in range(3):
        n = 80
        m = 80
        budget = 255
        right_labels = [[rng.choice(labels) for _ in range(m)] for _ in range(n + 1)]
        down_labels = [[rng.choice(labels) for _ in range(m + 1)] for _ in range(n)]
        cases.append((n, m, right_labels, down_labels, budget))
    return cases
