SPEC = '''Given a rectangular grid of 0/1 values, return the number of paths from the top-left cell to the bottom-right cell that move only right or down and whose XOR of the traversed cell values equals 0, modulo 10^9 + 7.

The function signature is:

xor_path_count_in_grid(grid)

- `grid` is a list of lists of integers, each cell is either 0 or 1.
- A path starts at `grid[0][0]`, ends at `grid[-1][-1]`, and consists only of moving one cell to the right or one cell down.
- The XOR is computed over the cell values traversed by the path, including the start and end cells.
- Return an integer modulo 10^9 + 7.
- If the grid is empty (no cells), return 0.

Input size limits: for nonempty grids, 1 <= number of rows <= 1000 and 1 <= number of columns <= 1000. The solution must handle the largest grids in about a second.

Worked example:

xor_path_count_in_grid([[1, 1, 0], [0, 0, 1]]) == 1
'''

ENTRY = "xor_path_count_in_grid"

def brute(grid):
    if not grid:
        return 0
    if not grid[0]:
        return 0
    rows = len(grid)
    cols = len(grid[0])
    mod = 10**9 + 7
    count = 0

    def dfs(i, j, acc):
        nonlocal count
        if i == rows - 1 and j == cols - 1:
            if acc == 0:
                count = (count + 1) % mod
            return
        if j + 1 < cols:
            dfs(i, j + 1, acc ^ grid[i][j + 1])
        if i + 1 < rows:
            dfs(i + 1, j, acc ^ grid[i + 1][j])

    dfs(0, 0, grid[0][0])
    return count

def gen_small(rng):
    cases = [
        ([],),
        ([[]],),
        ([[0]],),
        ([[1]],),
        ([[0, 0]],),
        ([[1, 1]],),
        ([[0, 1]],),
        ([[1, 0]],),
        ([[0], [0]],),
        ([[1], [1]],),
        ([[0], [1]],),
        ([[1], [0]],),
        ([[0, 0, 0]],),
        ([[1, 1, 1]],),
        ([[0, 1, 0]],),
        ([[1, 0, 1]],),
        ([[0, 0], [0, 0]],),
        ([[1, 1], [1, 1]],),
        ([[1, 1], [0, 1]],),
        ([[1, 1, 0], [0, 0, 1]],),
        ([[1, 0], [0, 1]],),
        ([[0, 1], [1, 0]],),
        ([[1, 0, 1], [1, 0, 1]],),
        ([[0, 1, 1], [1, 1, 0]],),
        ([[1, 1, 1], [0, 0, 0]],),
        ([[0, 0, 0], [1, 1, 1]],),
        ([[1, 0, 0], [0, 1, 0], [0, 0, 1]],),
        ([[1, 1, 1], [1, 1, 1], [1, 1, 1]],),
        ([[0, 1, 0], [1, 0, 1], [0, 1, 0]],),
    ]
    for _ in range(6):
        r = rng.randint(1, 3)
        c = rng.randint(1, 3)
        cases.append(([[rng.randint(0, 1) for _ in range(c)] for __ in range(r)],))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        cases.append(([[rng.randint(0, 1) for _ in range(1000)] for __ in range(1000)],))
    return cases
