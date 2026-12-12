SPEC = '''
minimum_color_budget_path_weight_grid(weights, colors, budgets)

You are given an m by n grid. weights[i][j] is a nonnegative integer cell weight. colors[i][j] is a color index in {0, 1, 2}. budgets is a list of three nonnegative integers: budgets[c] is the maximum number of cells of color c that may be used on the path.

Start at cell (0, 0) and finish at cell (m - 1, n - 1). From a cell you may move only one step down to (i + 1, j) or one step right to (i, j + 1). Every cell used on the path consumes one unit of the budget of its color. The path may not use more cells of any color than that color's budget.

Return the minimum possible sum of weights[i][j] over all valid paths from (0, 0) to (m - 1, n - 1). If no valid path exists, return None.

Input limits: m and n are between 0 and 22 inclusive. If m or n is 0, return None. colors are in {0, 1, 2}. budgets are integers between 0 and 15. weights are integers between 0 and 99. The largest inputs are 22 by 22 grids with three colors and budgets up to 15; a correct solution must handle them in about a second.

Worked example:
weights = [[5, 1], [2, 4]]
colors = [[0, 0], [0, 1]]
budgets = [2, 1, 0]
The path through the top row uses cells (0, 0), (0, 1), (1, 1), costing 5 + 1 + 4 = 10 and using two color-0 cells and one color-1 cell, which is within budget. The other path costs 5 + 2 + 4 = 11. Return 10.
'''

ENTRY = "minimum_color_budget_path_weight_grid"


def brute(weights, colors, budgets):
    if not weights:
        return None
    m = len(weights)
    n = len(weights[0])
    if n == 0:
        return None

    INF = float("inf")

    def search(i, j, used, cost):
        if i == m - 1 and j == n - 1:
            return cost
        best = INF
        for di, dj in ((1, 0), (0, 1)):
            ni, nj = i + di, j + dj
            if ni >= m or nj >= n:
                continue
            color = colors[ni][nj]
            if used[color] >= budgets[color]:
                continue
            used[color] += 1
            value = search(ni, nj, used, cost + weights[ni][nj])
            used[color] -= 1
            if value < best:
                best = value
        return best

    start_color = colors[0][0]
    if budgets[start_color] < 1:
        return None
    used = [0, 0, 0]
    used[start_color] = 1
    result = search(0, 0, used, weights[0][0])
    if result is INF:
        return None
    return int(result)


def gen_small(rng):
    cases = [
        ([], [], [0, 0, 0]),
        ([[]], [[]], [0, 0, 0]),
        ([[5]], [[0]], [1, 0, 0]),
        ([[5]], [[0]], [0, 0, 0]),
        ([[7]], [[1]], [0, 1, 0]),
        ([[7]], [[2]], [0, 0, 1]),
        ([[3, 4]], [[0, 0]], [2, 0, 0]),
        ([[3, 4]], [[0, 1]], [1, 1, 0]),
        ([[3, 4]], [[0, 1]], [1, 0, 0]),
        ([[3], [4]], [[0], [0]], [2, 0, 0]),
        ([[3], [4]], [[0], [1]], [1, 1, 0]),
        ([[3], [4]], [[0], [1]], [1, 0, 0]),
        ([[1, 2], [3, 4]], [[0, 0], [0, 0]], [3, 0, 0]),
        ([[1, 2], [3, 4]], [[0, 0], [0, 0]], [2, 0, 0]),
        ([[5, 6], [7, 8]], [[0, 1], [1, 0]], [2, 1, 0]),
        ([[1, 1], [1, 1]], [[0, 0], [0, 0]], [3, 0, 0]),
        ([[0, 99, 0]], [[0, 0, 0]], [3, 0, 0]),
        ([[99, 0, 99]], [[0, 0, 0]], [3, 0, 0]),
        ([[2, 2], [2, 2]], [[1, 1], [1, 1]], [0, 3, 0]),
        ([[2, 2], [2, 2]], [[1, 1], [1, 1]], [0, 2, 0]),
        ([[4, 1, 9], [8, 2, 7], [6, 3, 5]], [[0, 1, 2], [1, 2, 0], [2, 0, 1]], [2, 2, 2]),
        ([[4, 1, 9], [8, 2, 7], [6, 3, 5]], [[0, 1, 2], [1, 2, 0], [2, 0, 1]], [1, 1, 1]),
    ]
    while len(cases) < 25:
        m = rng.randint(1, 3)
        n = rng.randint(1, 3)
        weights = [[rng.randint(0, 9) for _ in range(n)] for _ in range(m)]
        colors = [[rng.randint(0, 2) for _ in range(n)] for _ in range(m)]
        budgets = [rng.randint(0, 4) for _ in range(3)]
        cases.append((weights, colors, budgets))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        m = 22
        n = 22
        weights = [[rng.randint(0, 99) for _ in range(n)] for _ in range(m)]
        colors = [[(i + j) % 3 for j in range(n)] for i in range(m)]
        budgets = [15, 14, 14]
        cases.append((weights, colors, budgets))
    return cases
