SPEC = '''xor_gate_grid_path_parity(grid): grid is a rectangular list of lists of integers. Each cell value is in the range 0..255. A path starts at the top-left cell and moves only right or down to the bottom-right cell. The path value is the xor of the cell values along the path. Return the minimum path value achievable by any path. If grid is empty (no rows, or any row is empty), return None. Input limits: 1 <= number of rows, number of columns <= 160; cell values 0..255. A solution must handle the largest grids in about one second. Example: grid = [[1, 2], [3, 4]]; the two path values are 1 ^ 2 ^ 4 = 7 and 1 ^ 3 ^ 4 = 6, so the return value is 6.'''
ENTRY = "xor_gate_grid_path_parity"

def brute(grid):
    if not grid or any(len(row) == 0 for row in grid):
        return None
    m = len(grid)
    n = len(grid[0])
    best = None

    def rec(i, j, acc):
        nonlocal best
        acc ^= grid[i][j]
        if i == m - 1 and j == n - 1:
            if best is None or acc < best:
                best = acc
            return
        if j + 1 < n:
            rec(i, j + 1, acc)
        if i + 1 < m:
            rec(i + 1, j, acc)

    rec(0, 0, 0)
    return best

def gen_small(rng):
    cases = [
        ([],),
        ([[]],),
        ([[0]],),
        ([[1]],),
        ([[255]],),
        ([[1, 2], [3, 4]],),
        ([[0, 0], [0, 0]],),
        ([[1, 1], [1, 1]],),
        ([[5, 7], [9, 11]],),
        ([[0, 1, 0], [1, 0, 1], [0, 1, 0]],),
        ([[2, 0, 3], [1, 4, 5]],),
        ([[8, 9, 10, 11]],),
        ([[4], [5], [6]],),
    ]
    while len(cases) < 25:
        rows = rng.randint(1, 4)
        cols = rng.randint(1, 4)
        grid = [[rng.randint(0, 7) for _ in range(cols)] for _ in range(rows)]
        cases.append((grid,))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        rows, cols = 160, 160
        grid = [[rng.randint(0, 255) for _ in range(cols)] for _ in range(rows)]
        cases.append((grid,))
    return cases
