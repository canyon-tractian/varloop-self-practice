import random

SPEC = '''
monotone_grid_budget_path_count(grid, budget, threshold)

grid is a rectangular m x n list of lists of nonnegative integers. A path starts at grid[0][0], ends at grid[m-1][n-1], and moves only one cell right or one cell down. A cell is forbidden if its weight is greater than threshold. The path weight is the sum of the weights of all cells visited, including the start and end cells. Count paths whose total weight is at most budget. Return the count modulo 1_000_000_007.

Input limits: 1 <= m,n <= 70, weights are integers from 0 to 9, threshold is an integer from 0 to 9, and budget is an integer from 0 to 80. The solution must handle the largest sizes in about a second.

Worked example:
grid = [[1, 2], [3, 4]], budget = 8, threshold = 4
The two monotone paths have weights 1+2+4 = 7 and 1+3+4 = 8, both at most 8 and with all cells at most 4, so the return value is 2.
'''

ENTRY = "monotone_grid_budget_path_count"

def brute(grid, budget, threshold):
    MOD = 1000000007
    if not grid or not grid[0]:
        return 0
    m = len(grid)
    n = len(grid[0])
    count = 0

    def rec(i, j, weight):
        nonlocal count
        if i >= m or j >= n:
            return
        w = grid[i][j]
        if w > threshold:
            return
        weight += w
        if weight > budget:
            return
        if i == m - 1 and j == n - 1:
            count += 1
            return
        rec(i + 1, j, weight)
        rec(i, j + 1, weight)

    rec(0, 0, 0)
    return count % MOD

def gen_small(rng):
    return [
        ([], 10, 5),
        ([[3]], 5, 5),
        ([[6]], 5, 5),
        ([[3]], 2, 5),
        ([[5]], 5, 5),
        ([[6]], 10, 5),
        ([[0]], 0, 0),
        ([[1, 2]], 3, 10),
        ([[1, 2]], 2, 10),
        ([[1, 2]], 3, 1),
        ([[1, 2]], 3, 2),
        ([[1], [2]], 3, 2),
        ([[1], [2]], 3, 1),
        ([[1, 2], [3, 4]], 10, 10),
        ([[1, 2], [3, 4]], 7, 10),
        ([[1, 2], [3, 4]], 8, 10),
        ([[1, 2], [3, 4]], 7, 2),
        ([[1, 2], [3, 4]], 10, 3),
        ([[1, 2], [3, 4]], 10, 4),
        ([[0, 0], [0, 0]], 0, 0),
        ([[5, 0], [0, 5]], 5, 5),
        ([[5, 0], [0, 5]], 10, 5),
        ([[1, 1, 1], [1, 1, 1]], 6, 1),
        ([[1, 1, 1], [1, 1, 1]], 3, 1),
        ([[1, 1, 1], [1, 1, 1]], 4, 1),
        ([[2, 2], [2, 2]], 8, 2),
        ([[2, 2], [2, 2]], 5, 2),
        ([[1, 2, 3], [4, 5, 6]], 20, 6),
        ([[1, 2, 3], [4, 5, 6]], 10, 6),
        ([[1, 2, 3], [4, 5, 6]], 100, 1),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        grid = [[rng.randint(0, 9) for _ in range(70)] for _ in range(70)]
        cases.append((grid, 80, 9))
    return cases
