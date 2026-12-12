SPEC = '''
count_monotone_paths_xor_balance(grid, target)

Given a directed grid graph, count source-to-sink monotone paths whose vertex xor equals a given target.

Signature:
    count_monotone_paths_xor_balance(grid, target)

Arguments:
    grid: a nonempty list of n rows, each row a list of m integers.
    target: an integer.

Rules:
    - Source is grid[0][0]; sink is grid[n-1][m-1].
    - From a cell, a path may move only right to (i, j+1) or down to (i+1, j).
    - The vertex xor of a path is the xor of the labels at every vertex visited, including source and sink.
    - Return the number of monotone source-to-sink paths whose vertex xor equals target.
    - Return an integer.

Input size limits:
    - 1 <= n, m <= 18.
    - Every grid label and target is an integer in [0, 32767].
    - The solution must handle the largest sizes in about a second.

Worked example:
    grid = [[1, 2], [3, 4]]
    target = 6
    return 1
    Explanation: the down-then-right path has labels 1, 3, 4 and xor 1 ^ 3 ^ 4 = 6; the right-then-down path has xor 1 ^ 2 ^ 4 = 7.
'''

ENTRY = "count_monotone_paths_xor_balance"

def brute(grid, target):
    if not grid:
        return 0
    n = len(grid)
    m = len(grid[0]) if n else 0
    if m == 0:
        return 0

    count = 0

    def rec(i, j, x):
        nonlocal count
        x ^= grid[i][j]
        if i == n - 1 and j == m - 1:
            if x == target:
                count += 1
            return
        if j + 1 < m:
            rec(i, j + 1, x)
        if i + 1 < n:
            rec(i + 1, j, x)

    rec(0, 0, 0)
    return count

def gen_small(rng):
    cases = [
        ([], 0),
        ([[5]], 5),
        ([[5]], 0),
        ([[1, 2]], 3),
        ([[1, 2]], 0),
        ([[1], [2]], 3),
        ([[1], [2]], 0),
        ([[0, 0], [0, 0]], 0),
        ([[0, 0], [0, 0]], 1),
        ([[1, 0], [0, 1]], 0),
        ([[1, 0], [0, 1]], 1),
        ([[1, 1], [1, 1]], 1),
        ([[1, 1], [1, 1]], 0),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 0),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 6),
        ([[0, 1, 0], [1, 0, 1], [0, 1, 0]], 0),
        ([[3, 2, 1], [0, 3, 2], [1, 0, 3]], 3),
        ([[2, 2, 2, 2], [2, 2, 2, 2]], 0),
        ([[2, 2, 2, 2], [2, 2, 2, 2]], 2),
        ([[1, 1, 1, 1, 1]], 1),
        ([[1, 1, 1, 1, 1]], 0),
        ([[1], [1], [1], [1], [1]], 1),
        ([[1], [1], [1], [1], [1]], 0),
        ([[4, 5, 6, 7], [8, 9, 10, 11], [12, 13, 14, 15], [16, 17, 18, 19]], 0),
        ([[4, 5, 6, 7], [8, 9, 10, 11], [12, 13, 14, 15], [16, 17, 18, 19]], 31),
    ]
    while len(cases) < 25:
        n = rng.randint(1, 4)
        m = rng.randint(1, 4)
        grid = [[rng.randint(0, 3) for _ in range(m)] for _ in range(n)]
        target = rng.randint(0, 3)
        cases.append((grid, target))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 18
        m = 18
        grid = [[rng.randint(0, 32767) for _ in range(m)] for _ in range(n)]
        target = rng.randint(0, 32767)
        cases.append((grid, target))
    return cases
