import random

SPEC = '''
layered_grid_forbidden_color_budget(grid, cost, budget, forbidden)

grid and cost are rectangular lists of ints with the same dimensions. grid[r][c] is the color of cell (r, c). cost[r][c] is the nonnegative cost of entering cell (r, c). budget is a list of nonnegative ints, one per color, giving the maximum number of cells of that color that may be used by the path. forbidden is a list of colors that may not be used at all.

Find a path from the top-left cell (0, 0) to the bottom-right cell (len(grid) - 1, len(grid[0]) - 1). Moves are to orthogonally adjacent cells inside the grid. A cell may be entered only if its color is not forbidden and the number of cells of that color already used by the path is below budget[color]. The path may not use more cells of any color than budget allows.

Return the minimum total cost of such a path, or -1 if no path exists.

Input size limits: grid dimensions are at most 7 by 7; there are at most 3 colors; budgets are between 0 and 2; costs are between 0 and 9; forbidden contains colors from 0 to len(budget) - 1. A correct solution must handle the largest allowed inputs in about one second.

Worked example:
grid = [[0, 1], [1, 1]]
cost = [[1, 2], [3, 4]]
budget = [1, 2]
forbidden = []
Return 7, using cells (0, 0) -> (0, 1) -> (1, 1).
'''

ENTRY = "layered_grid_forbidden_color_budget"


def brute(grid, cost, budget, forbidden):
    if not grid or not grid[0]:
        return -1
    forbidden_set = set(forbidden)
    rows = len(grid)
    cols = len(grid[0])

    def dfs(r, c, used, total):
        if r == rows - 1 and c == cols - 1:
            return total
        best = None
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if nr < 0 or nc < 0 or nr >= rows or nc >= cols:
                continue
            color = grid[nr][nc]
            if color in forbidden_set:
                continue
            if used[color] >= budget[color]:
                continue
            used[color] += 1
            value = dfs(nr, nc, used, total + cost[nr][nc])
            used[color] -= 1
            if value != -1 and (best is None or value < best):
                best = value
        return -1 if best is None else best

    start_color = grid[0][0]
    if start_color in forbidden_set or budget[start_color] < 1:
        return -1
    used = [0] * len(budget)
    used[start_color] = 1
    result = dfs(0, 0, used, cost[0][0])
    return result


def gen_small(rng):
    cases = [
        ([], [], [], []),
        ([[]], [[]], [1], []),
        ([[0]], [[5]], [1], []),
        ([[0]], [[5]], [1], [0]),
        ([[0]], [[5]], [0], []),
        ([[0]], [[0]], [1], []),
        ([[0, 1]], [[1, 2]], [1, 1], []),
        ([[0], [1]], [[1], [2]], [1, 1], []),
        ([[0, 0], [0, 0]], [[1, 1], [1, 1]], [4], []),
        ([[0, 1], [1, 0]], [[1, 2], [3, 4]], [1, 1], []),
        ([[0, 1], [1, 1]], [[1, 2], [3, 4]], [1, 2], []),
        ([[0, 0], [0, 1]], [[9, 9], [9, 1]], [2, 1], []),
        ([[0, 1, 0], [1, 0, 1], [0, 1, 0]], [[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1, 1, 1], []),
        ([[0, 1], [1, 0]], [[0, 0], [0, 0]], [1, 1], []),
        ([[2, 2], [2, 2]], [[7, 7], [7, 7]], [0, 0, 2], [2]),
        ([[0, 1], [1, 0]], [[0, 0], [0, 0]], [1, 1], [0]),
    ]
    for _ in range(24):
        rows = rng.randint(1, 2)
        cols = rng.randint(1, 2)
        if rng.random() < 0.15:
            rows, cols = 3, 3
        grid = [[rng.randint(0, 2) for _ in range(cols)] for _ in range(rows)]
        cost = [[rng.randint(0, 5) for _ in range(cols)] for _ in range(rows)]
        budget = [rng.randint(0, 1 if rows == 3 else 2) for _ in range(3)]
        forbidden = [c for c in range(3) if rng.random() < 0.2]
        cases.append((grid, cost, budget, forbidden))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        rows = cols = 7
        grid = [[rng.randint(0, 2) for _ in range(cols)] for _ in range(rows)]
        cost = [[rng.randint(0, 9) for _ in range(cols)] for _ in range(rows)]
        budget = [rng.randint(0, 2) for _ in range(3)]
        forbidden = [c for c in range(3) if rng.random() < 0.25]
        cases.append((grid, cost, budget, forbidden))
    return cases
