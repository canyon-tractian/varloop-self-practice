SPEC = '''grid_path_xor_budget_count(grid, budget)

Return the number of monotone paths from the top-left cell (0, 0) to the bottom-right cell (len(grid) - 1, len(grid[0]) - 1). A path moves only one cell to the right or one cell down. The xor of a path is the bitwise xor of every cell value on the path, including the start and finish cells. Return the count of paths whose xor is less than or equal to budget.

Rules:
- grid is a nonempty rectangular list of lists of integers.
- Every cell value is in [0, 255].
- budget is in [0, 255].
- rows and columns are at most 160.
- The answer can be very large; return a Python int.
- The solution must handle the largest allowed grids in about one second.

Worked example:
grid = [[1, 2], [3, 4]]
budget = 6
The two paths have xors 1 ^ 2 ^ 4 = 7 and 1 ^ 3 ^ 4 = 6. Only the second path satisfies xor <= 6, so the return value is 1.
'''

ENTRY = "grid_path_xor_budget_count"

def brute(grid, budget):
    if not grid or not grid[0]:
        return 0
    rows = len(grid)
    cols = len(grid[0])
    count = 0

    def rec(i, j, x):
        nonlocal count
        if i == rows - 1 and j == cols - 1:
            if x <= budget:
                count += 1
            return
        if j + 1 < cols:
            rec(i, j + 1, x ^ grid[i][j + 1])
        if i + 1 < rows:
            rec(i + 1, j, x ^ grid[i + 1][j])

    rec(0, 0, grid[0][0])
    return count

def gen_small(rng):
    cases = [
        ([[0]], 0),
        ([[0]], 255),
        ([[255]], 255),
        ([[255]], 0),
        ([[1]], 1),
        ([[1]], 0),
        ([[1, 2], [3, 4]], 6),
        ([[1, 2], [3, 4]], 7),
        ([[1, 2], [3, 4]], 5),
        ([[5]], 5),
        ([[0, 0, 0]], 0),
        ([[0], [0], [0]], 0),
        ([[255, 255], [255, 255]], 255),
        ([[255, 255], [255, 255]], 0),
        ([[1, 1], [1, 1]], 0),
        ([[1, 1], [1, 1]], 1),
        ([[2, 3], [4, 5]], 7),
        ([[2, 3], [4, 5]], 6),
        ([[9, 8, 7], [6, 5, 4]], 15),
        ([[9, 8, 7], [6, 5, 4]], 14),
    ]
    while len(cases) < 25:
        rows = rng.randint(1, 3)
        cols = rng.randint(1, 3)
        grid = [[rng.randint(0, 3) for _ in range(cols)] for _ in range(rows)]
        budget = rng.randint(0, 3)
        cases.append((grid, budget))
    return cases

def gen_large(rng):
    cases = []
    for budget in (0, 255, 128):
        grid = [[rng.randint(0, 255) for _ in range(160)] for _ in range(160)]
        cases.append((grid, budget))
    return cases
