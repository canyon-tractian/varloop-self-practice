import random

SPEC = '''
minimum_linear_separator_color_count_dp(grid, p)

grid is an n by m binary matrix, where grid[i][j] is 0 or 1. p is 0 or 1.
A cell (i, j) is forbidden when (i + j) % 2 == p.

A cut is a sequence b[0], ..., b[m-1] of integers in [0, n-1] such that:
- b[0] == 0 and b[m-1] == n-1;
- b is nondecreasing: b[j] <= b[j+1] for all j;
- every path cell (b[j], j) is not forbidden.

The path cells are (b[0], 0), (b[1], 1), ..., (b[m-1], m-1).
The cost of a cut is:

    sum over j in [0, m-1] of sum over i in [b[j]+1, n-1] of grid[i][j]

Return the minimum cost over all valid cuts. Return -1 if no valid cut exists.
If grid is empty, return -1.

Input limits: 1 <= n, m <= 150. grid entries are 0 or 1. p is 0 or 1.
The solution must handle the largest sizes in about a second.

Worked example:
grid = [[0, 1], [1, 0]]
p = 1

The only possible cut is b = [0, 1]. Path cells are (0, 0) and (1, 1), neither forbidden for p = 1.
Cost = grid[1][0] = 1.
Return 1.
'''

ENTRY = "minimum_linear_separator_color_count_dp"


def brute(grid, p):
    n = len(grid)
    m = len(grid[0]) if n else 0
    if n == 0 or m == 0:
        return -1

    b = [0] * m
    best = None

    def cost_of(b):
        total = 0
        for j in range(m):
            for i in range(b[j] + 1, n):
                total += grid[i][j]
        return total

    def rec(j, prev):
        nonlocal best
        if j == m:
            if b[-1] != n - 1:
                return
            cost = cost_of(b)
            if best is None or cost < best:
                best = cost
            return
        for v in range(prev, n):
            if (v + j) % 2 == p:
                continue
            b[j] = v
            rec(j + 1, v)

    if m == 1:
        if n != 1:
            return -1
        if (0 + 0) % 2 == p:
            return -1
        return 0

    b[0] = 0
    if (0 + 0) % 2 == p:
        return -1
    rec(1, 0)
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        ([], 0),
        ([[]], 1),
        ([[0]], 0),
        ([[0]], 1),
        ([[1]], 1),
        ([[0, 1], [1, 0]], 1),
        ([[0, 1], [1, 0]], 0),
        ([[1, 1], [1, 1]], 0),
        ([[1, 1], [1, 1]], 1),
        ([[0, 0], [0, 1]], 0),
        ([[0, 0], [0, 1]], 1),
        ([[0, 1], [0, 1]], 1),
        ([[1, 0], [0, 1]], 0),
        ([[0, 0, 0], [0, 0, 0], [0, 0, 0]], 0),
        ([[1, 0, 1], [0, 1, 0], [1, 0, 1]], 1),
    ]
    for _ in range(12):
        n = rng.randint(1, 3)
        m = rng.randint(1, 3)
        grid = [[rng.randint(0, 1) for _ in range(m)] for _ in range(n)]
        p = rng.randint(0, 1)
        cases.append((grid, p))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150
        m = 150
        grid = [[rng.randint(0, 1) for _ in range(m)] for _ in range(n)]
        p = rng.randint(0, 1)
        cases.append((grid, p))
    return cases
