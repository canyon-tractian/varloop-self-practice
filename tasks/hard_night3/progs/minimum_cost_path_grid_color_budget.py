import random

SPEC = '''
minimum_cost_path_grid_color_budget(grid, color_weight, budget)

Find the minimum-cost monotone path from the top-left cell to the bottom-right cell of a grid.
Movement is only right or down. The path may visit each cell at most once.

grid and color_weight are h by w lists of nonnegative integers. grid[i][j] is the cost of cell (i, j).
color_weight[i][j] is the color weight of cell (i, j). The total color weight of a path is the sum of
color_weight over all cells visited, including the start and end cells.

Return the minimum possible path cost as an integer, or None if no monotone path from (0, 0) to (h - 1, w - 1)
has total color weight at most budget. If grid is empty or has an empty row, return None.

Input limits: h and w are between 1 and 120, or grid is empty. budget is between 0 and 300.
grid values are between 0 and 100. color_weight values are between 0 and 10.
The solution must handle the largest allowed sizes in about a second.

Worked example:
grid = [[1, 2], [3, 4]]
color_weight = [[1, 1], [1, 1]]
budget = 3
The two paths cost 7 (right then down) and 8 (down then right); both have color weight 3.
Return 7.
'''

ENTRY = "minimum_cost_path_grid_color_budget"


def brute(grid, color_weight, budget):
    if not grid or not grid[0]:
        return None
    h = len(grid)
    w = len(grid[0])
    if any(len(row) != w for row in grid):
        return None
    if any(len(row) != w for row in color_weight):
        return None

    best = None

    def rec(i, j, cost, cw):
        nonlocal best
        if cw > budget:
            return
        if i == h - 1 and j == w - 1:
            if best is None or cost < best:
                best = cost
            return
        if j + 1 < w:
            rec(i, j + 1, cost + grid[i][j + 1], cw + color_weight[i][j + 1])
        if i + 1 < h:
            rec(i + 1, j, cost + grid[i + 1][j], cw + color_weight[i + 1][j])

    rec(0, 0, grid[0][0], color_weight[0][0])
    return best


def gen_small(rng):
    cases = [
        ([], [], 0),
        ([[]], [[]], 5),
        ([[7]], [[3]], 3),
        ([[7]], [[4]], 3),
        ([[0]], [[0]], 0),
        ([[5, 1]], [[2, 2]], 4),
        ([[5, 1]], [[2, 2]], 3),
        ([[5], [1]], [[2], [2]], 4),
        ([[5], [1]], [[2], [2]], 3),
        ([[1, 2], [3, 4]], [[1, 1], [1, 1]], 3),
        ([[1, 2], [3, 4]], [[1, 1], [1, 1]], 2),
        ([[2, 2], [2, 2]], [[0, 0], [0, 0]], 0),
        ([[1, 9], [9, 1]], [[0, 0], [0, 0]], 0),
        ([[1, 100], [100, 1]], [[10, 0], [0, 10]], 10),
        ([[1, 100], [100, 1]], [[10, 0], [0, 10]], 9),
        ([[4, 1, 4]], [[1, 1, 1]], 3),
        ([[4, 1, 4]], [[1, 1, 1]], 2),
        ([[4], [1], [4]], [[1], [1], [1]], 3),
        ([[4], [1], [4]], [[1], [1], [1]], 2),
        ([[1, 2, 3], [4, 5, 6]], [[0, 0, 0], [0, 0, 0]], 0),
        ([[1, 2, 3], [4, 5, 6]], [[1, 1, 1], [1, 1, 1]], 5),
        ([[0, 0, 0, 0]], [[0, 0, 0, 0]], 0),
        ([[9, 9, 9], [9, 9, 9], [9, 9, 9]], [[0, 0, 0], [0, 0, 0], [0, 0, 0]], 0),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[1, 0, 1], [0, 1, 0], [1, 0, 1]], 3),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[1, 0, 1], [0, 1, 0], [1, 0, 1]], 2),
    ]
    while len(cases) < 30:
        h = rng.randint(1, 3)
        w = rng.randint(1, 3)
        grid = [[rng.randint(0, 20) for _ in range(w)] for _ in range(h)]
        cw = [[rng.randint(0, 4) for _ in range(w)] for _ in range(h)]
        budget = rng.randint(0, 8)
        cases.append((grid, cw, budget))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        h = 120
        w = 120
        grid = [[rng.randint(0, 20) for _ in range(w)] for _ in range(h)]
        cw = [[rng.randint(0, 3) for _ in range(w)] for _ in range(h)]
        budget = 250
        cases.append((grid, cw, budget))
    return cases
