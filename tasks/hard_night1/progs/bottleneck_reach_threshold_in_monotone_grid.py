SPEC = '''
bottleneck_reach_threshold_in_monotone_grid(grid)

grid is a list of rows, read from bottom to top. Each row is read from left to right.
Cells with value -1 are blocked obstacles. All other cells have integer weights from 0 to 10**9 inclusive.
From the bottom-left cell (0, 0), a path may move only one step to the right or one step upward.
The target is the top-right cell (len(grid) - 1, len(grid[0]) - 1).
The bottleneck cell weight of a path is the maximum cell weight among the cells on the path, including the start and end cells.
Return the smallest possible bottleneck cell weight over all valid paths from the bottom-left cell to the top-right cell.
If the start or end cell is blocked, or no valid path exists, return -1.
An empty grid, or a grid containing an empty row, has no path and returns -1.

Input size limits: the grid may have up to 150 rows and 150 columns, so at most 22500 cells.
The solution must handle the largest sizes in about one second.

Worked example:
grid = [
    [4, 1, 2],
    [3, 2, 1],
    [5, 6, 0],
]
A valid path is (0, 0) -> (0, 1) -> (1, 1) -> (1, 2) -> (2, 2), with cell weights 4, 1, 2, 1, 0.
Its bottleneck weight is 4. Since the start cell has weight 4, no path can have a smaller bottleneck weight.
Return value: 4
'''

ENTRY = "bottleneck_reach_threshold_in_monotone_grid"


def brute(grid):
    if not grid:
        return -1
    try:
        n = len(grid)
        m = len(grid[0])
    except TypeError:
        return -1
    if m == 0:
        return -1
    for row in grid:
        if len(row) != m:
            return -1

    if grid[0][0] == -1 or grid[n - 1][m - 1] == -1:
        return -1

    best = None

    def rec(i, j, current_max):
        nonlocal best
        value = grid[i][j]
        if current_max is None:
            current_max = value
        else:
            current_max = max(current_max, value)

        if i == n - 1 and j == m - 1:
            if best is None or current_max < best:
                best = current_max
            return

        if j + 1 < m and grid[i][j + 1] != -1:
            rec(i, j + 1, current_max)
        if i + 1 < n and grid[i + 1][j] != -1:
            rec(i + 1, j, current_max)

    rec(0, 0, None)
    return -1 if best is None else best


def gen_small(rng):
    return [
        ([],),
        ([[]],),
        ([[5]],),
        ([[-1]],),
        ([[0]],),
        ([[10**9]],),
        ([[3, 4], [5, 6]],),
        ([[9, 1], [1, 9]],),
        ([[2, 8], [8, 2]],),
        ([[4, 1], [1, 4]],),
        ([[1, 9], [9, 1]],),
        ([[5, 5], [5, 5]],),
        ([[7, 7], [7, 8]],),
        ([[1, 2, 3]],),
        ([[1], [2], [3]],),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 0]],),
        ([[1, -1, 3], [4, 5, 6], [7, 8, 9]],),
        ([[1, 2, -1], [3, 4, 5], [6, 7, 8]],),
        ([[1, 2, 3], [4, -1, 6], [7, 8, 9]],),
        ([[1, 2, 3], [4, 5, 6], [7, 8, -1]],),
        ([[-1, 2, 3], [4, 5, 6], [7, 8, 9]],),
        ([[1, -1, -1], [-1, -1, -1], [-1, -1, 2]],),
        ([[5, 1, 1], [1, 1, 1], [1, 1, 5]],),
        ([[9, 1, 1], [1, 1, 1], [1, 1, 9]],),
        ([[2, 2, 2], [2, 2, 2], [2, 2, 2]],),
        ([[0, 0, 0], [0, 0, 0], [0, 0, 0]],),
        ([[10**9, 0, 0], [0, 0, 0], [0, 0, 10**9]],),
        ([[3, 1, 2], [1, 2, 3], [2, 3, 1]],),
        ([[4, 1, 1], [1, 1, 1], [1, 1, 2]],),
        ([[6, 2, 2], [2, 3, 2], [2, 2, 4]],),
    ]


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150
        m = 150
        grid = [
            [rng.randint(0, 10**9) for _ in range(m)]
            for _ in range(n)
        ]
        for _ in range(90):
            i = rng.randrange(n)
            j = rng.randrange(m)
            if (i, j) not in ((0, 0), (n - 1, m - 1)):
                grid[i][j] = -1
        cases.append((grid,))
    return cases
