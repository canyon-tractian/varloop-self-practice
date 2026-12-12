import random

SPEC = '''
two_color_grid_path_xor_budget(grid, start, finish, budget, modulus)

grid is a list of rows of 0/1 integers. start and finish are (row, col) tuples.
A path moves only right (col + 1) or down (row + 1), from start to finish.
The path xor is the bitwise xor of the grid values on all visited cells, including
start and finish. The path ones count is the number of visited cells whose value
is 1. A path is valid iff path_ones <= budget and (path_xor % modulus) == 0.
Return the number of valid paths as an integer.

Rules:
- If grid is empty, or start/finish are outside the grid, or finish is not reachable
  from start by right/down moves, return 0.
- budget is a nonnegative integer. modulus is a positive integer.
- Limits: grid dimensions are at most 80 by 80; budget is at most 80; modulus is
  between 1 and 10. The largest cases are 80 by 80 grids with budget 80 and
  modulus 2. A correct solution must handle all three largest cases in about a
  second.

Worked example:
grid = [[1, 1], [0, 0]]
start = (0, 0), finish = (1, 1), budget = 2, modulus = 2
The right-then-down path visits 1, 1, 0: ones = 2, xor = 0, residue = 0, valid.
The down-then-right path visits 1, 0, 0: ones = 1, xor = 1, residue = 1, invalid.
Return 1.
'''

ENTRY = "two_color_grid_path_xor_budget"


def brute(grid, start, finish, budget, modulus):
    if not grid:
        return 0
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    if cols == 0:
        return 0

    sr, sc = start
    fr, fc = finish
    if sr < 0 or sc < 0 or fr < 0 or fc < 0:
        return 0
    if sr >= rows or sc >= cols or fr >= rows or fc >= cols:
        return 0
    if fr < sr or fc < sc:
        return 0

    count = 0

    def dfs(r, c, xor_val, ones):
        nonlocal count
        if r == fr and c == fc:
            if ones <= budget and (xor_val % modulus) == 0:
                count += 1
            return
        for dr, dc in ((0, 1), (1, 0)):
            nr, nc = r + dr, c + dc
            if nr > fr or nc > fc:
                continue
            if nr >= rows or nc >= cols:
                continue
            v = grid[nr][nc]
            if ones + v > budget:
                continue
            dfs(nr, nc, xor_val ^ v, ones + v)

    dfs(sr, sc, grid[sr][sc], grid[sr][sc])
    return count


def gen_small(rng):
    cases = [
        ([], (0, 0), (0, 0), 0, 1),
        ([[]], (0, 0), (0, 0), 0, 1),
        ([[0]], (0, 0), (0, 0), 0, 1),
        ([[1]], (0, 0), (0, 0), 0, 2),
        ([[1]], (0, 0), (0, 0), 1, 1),
        ([[1]], (0, 0), (0, 0), 1, 2),
        ([[0, 0], [0, 0]], (0, 0), (1, 1), 0, 2),
        ([[1, 1], [1, 1]], (0, 0), (1, 1), 2, 2),
        ([[1, 1], [1, 1]], (0, 0), (1, 1), 0, 2),
        ([[1, 0], [0, 1]], (0, 0), (1, 1), 2, 2),
        ([[1, 0], [0, 1]], (0, 0), (1, 1), 1, 2),
        ([[1, 1], [0, 0]], (0, 0), (1, 1), 2, 2),
        ([[1, 1], [0, 0]], (0, 0), (1, 1), 1, 2),
        ([[0, 1], [1, 0]], (0, 0), (1, 1), 1, 2),
        ([[0, 1], [1, 0]], (0, 0), (1, 1), 2, 2),
        ([[1, 0, 1], [0, 1, 0], [1, 0, 1]], (0, 0), (2, 2), 2, 2),
        ([[1, 0, 1], [0, 1, 0], [1, 0, 1]], (0, 0), (2, 2), 10, 1),
        ([[1, 0], [0, 1]], (0, 0), (1, 1), 5, 1),
        ([[1, 0], [0, 1]], (0, 0), (1, 1), 5, 3),
        ([[1, 1], [1, 1]], (0, 0), (1, 1), 3, 2),
        ([[0, 0], [0, 0]], (1, 1), (0, 0), 0, 1),
        ([[0]], (0, 0), (1, 0), 0, 1),
        ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], (0, 0), (2, 2), 3, 2),
    ]
    while len(cases) < 30:
        rows = rng.randint(1, 3)
        cols = rng.randint(1, 3)
        grid = [[rng.randint(0, 1) for _ in range(cols)] for _ in range(rows)]
        start = (rng.randint(0, rows - 1), rng.randint(0, cols - 1))
        finish = (rng.randint(start[0], rows - 1), rng.randint(start[1], cols - 1))
        budget = rng.randint(0, rows + cols)
        modulus = rng.randint(1, 2)
        cases.append((grid, start, finish, budget, modulus))
    return cases


def gen_large(rng):
    random_grid = [[rng.randint(0, 1) for _ in range(80)] for _ in range(80)]
    return [
        ([[0 for _ in range(80)] for _ in range(80)], (0, 0), (79, 79), 80, 2),
        ([[1 for _ in range(80)] for _ in range(80)], (0, 0), (79, 79), 80, 2),
        (random_grid, (0, 0), (79, 79), 80, 2),
    ]
