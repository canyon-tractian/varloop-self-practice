SPEC = '''
count_grid_paths_by_forbidden_cell_parity(grid, parity, max_forbidden)

Given an n by m grid of cell weights, return the number of monotone paths from the top-left cell (0, 0) to the bottom-right cell (n - 1, m - 1) whose number of forbidden-cell visits satisfies the requested parity and count bound.

Rules:
- grid is a list of n lists, each of length m. Every cell weight is an integer from 0 to 9.
- A cell with weight 0 is blocked and cannot be entered.
- A cell with weight 1 is a forbidden cell; visiting it adds 1 to the forbidden-cell visit count. Cells with weights 2 through 9 are ordinary traversable cells.
- A path moves only one cell to the right or one cell down. It starts at (0, 0) and ends at (n - 1, m - 1). The visit count includes the start cell and the end cell.
- parity is 0 or 1. The path is valid only if the number of forbidden-cell visits has the same parity as parity (0 means even, 1 means odd).
- max_forbidden is a nonnegative integer. The path is valid only if the number of forbidden-cell visits is at most max_forbidden.
- Return the number of valid paths as a Python integer. If no valid path exists, return 0.

Input size limits: 1 <= n, m <= 700. 0 <= parity <= 1. 0 <= max_forbidden <= 3. A solution must handle the largest inputs in about one second.

Worked example:
grid = [[1, 2], [2, 2]]
count_grid_paths_by_forbidden_cell_parity(grid, 1, 1)
There are two monotone paths from (0, 0) to (1, 1): right then down, or down then right. Each path visits exactly one forbidden cell, the start cell (0, 0), so the forbidden-cell visit count is 1. That count has odd parity and is at most 1, so both paths are valid. The return value is 2.
'''

ENTRY = "count_grid_paths_by_forbidden_cell_parity"


def brute(grid, parity, max_forbidden):
    n = len(grid)
    if n == 0:
        return 0
    m = len(grid[0])
    if m == 0:
        return 0

    def rec(i, j, bad):
        if i == n - 1 and j == m - 1:
            if bad <= max_forbidden and (bad % 2) == parity:
                return 1
            return 0
        total = 0
        for di, dj in ((0, 1), (1, 0)):
            ni, nj = i + di, j + dj
            if ni < n and nj < m:
                w = grid[ni][nj]
                if w == 0:
                    continue
                add = 1 if w == 1 else 0
                if bad + add <= max_forbidden:
                    total += rec(ni, nj, bad + add)
        return total

    if grid[0][0] == 0 or grid[n - 1][m - 1] == 0:
        return 0
    start_bad = 1 if grid[0][0] == 1 else 0
    if start_bad > max_forbidden:
        return 0
    return rec(0, 0, start_bad)


def gen_small(rng):
    cases = [
        ([[2]], 0, 0),
        ([[2]], 1, 0),
        ([[1]], 1, 0),
        ([[1]], 1, 1),
        ([[1]], 0, 1),
        ([[0]], 0, 3),
        ([[9]], 0, 0),
        ([[1, 1]], 0, 2),
        ([[1, 1]], 1, 2),
        ([[1, 1]], 0, 1),
        ([[1], [1]], 0, 2),
        ([[1], [1]], 1, 2),
        ([[0, 1], [1, 1]], 0, 3),
        ([[1, 1], [1, 0]], 0, 3),
        ([[1, 0], [0, 1]], 0, 3),
        ([[1, 2, 1]], 0, 2),
        ([[1, 2, 1]], 1, 2),
        ([[1, 2, 1]], 0, 1),
        ([[2, 1, 1, 1]], 1, 3),
        ([[2, 1, 1, 1]], 0, 3),
        ([[2, 1, 1, 1]], 1, 2),
        ([[1, 2], [2, 1]], 1, 2),
        ([[1, 2], [2, 2]], 1, 1),
        ([[1, 2], [2, 2]], 0, 1),
        ([[1, 2], [2, 2]], 1, 0),
    ]
    for _ in range(30):
        n = rng.randint(1, 4)
        m = rng.randint(1, 4)
        grid = [[rng.choice([0, 1, 2, 9]) for _ in range(m)] for _ in range(n)]
        cases.append((grid, rng.randint(0, 1), rng.randint(0, 2)))
    return cases


def gen_large(rng):
    cases = []
    for parity, max_forbidden in ((0, 2), (1, 3), (1, 0)):
        n = 700
        m = 700
        grid = []
        for i in range(n):
            row = []
            for j in range(m):
                if i == 0 or j == m - 1:
                    w = 2
                else:
                    w = rng.choice([0, 1, 2, 3, 9])
                row.append(w)
            grid.append(row)
        cases.append((grid, parity, max_forbidden))
    return cases
