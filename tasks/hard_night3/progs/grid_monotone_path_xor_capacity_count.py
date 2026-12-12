import random

SPEC = '''
grid_monotone_path_xor_capacity_count(grid, forbidden, forbidden_parity, capacity)

grid is an R by C list of lists of integers. R and C are between 1 and 40 inclusive.
Every cell value is between 0 and 255 inclusive.
forbidden is a list of [r, c] cells that may not be visited.
forbidden_parity is either 0 or 1. A cell whose value & 1 equals forbidden_parity may not be visited.
capacity is a nonnegative integer between 0 and 31 inclusive.
Moves are only from a cell to the cell directly to its right or the cell directly below it.
The path xor is the bitwise xor of the values of all visited cells, including the start cell (0, 0) and the end cell (R - 1, C - 1).
Count monotone paths from (0, 0) to (R - 1, C - 1) that visit no forbidden cell, visit no cell whose value parity equals forbidden_parity, and whose path xor is at most capacity.
Return the count as an integer.

Input size limits: 1 <= R, C <= 40, 0 <= value <= 255, 0 <= capacity <= 31, forbidden size <= 100, forbidden_parity in {0, 1}. A correct solution must handle the largest inputs in about a second.

Worked example:
grid = [[1, 3], [5, 7]]
forbidden = []
forbidden_parity = 0
capacity = 7
The two monotone paths are (0,0)->(0,1)->(1,1) with xor 1 ^ 3 ^ 7 = 5, and (0,0)->(1,0)->(1,1) with xor 1 ^ 5 ^ 7 = 3. Both are at most 7, so the return value is 2.
'''

ENTRY = "grid_monotone_path_xor_capacity_count"

def brute(grid, forbidden, forbidden_parity, capacity):
    if not grid:
        return 0
    R = len(grid)
    C = len(grid[0]) if R else 0
    if C == 0:
        return 0
    forb = set((cell[0], cell[1]) for cell in forbidden)
    count = 0

    def dfs(i, j, xor):
        nonlocal count
        if (i, j) in forb:
            return
        v = grid[i][j]
        if (v & 1) == forbidden_parity:
            return
        xor ^= v
        if xor > capacity:
            return
        if i == R - 1 and j == C - 1:
            count += 1
            return
        for di, dj in ((0, 1), (1, 0)):
            ni, nj = i + di, j + dj
            if ni < R and nj < C:
                dfs(ni, nj, xor)

    dfs(0, 0, 0)
    return count

def gen_small(rng):
    cases = [
        ([[0]], [], 1, 0),
        ([[5]], [], 1, 10),
        ([[5]], [], 0, 4),
        ([[5]], [], 0, 5),
        ([[1, 3]], [], 0, 4),
        ([[1, 3]], [], 0, 1),
        ([[1, 3], [5, 7]], [], 0, 7),
        ([[1, 3], [5, 7]], [[0, 1]], 0, 7),
        ([[1, 3], [5, 7]], [[1, 0]], 0, 7),
        ([[2, 4], [6, 8]], [], 0, 15),
        ([[2, 4], [6, 8]], [], 1, 15),
        ([[1, 1], [1, 1]], [], 0, 0),
        ([[1, 1], [1, 1]], [], 0, 1),
        ([[7, 7], [7, 7]], [], 1, 0),
        ([[7, 7], [7, 7]], [], 0, 7),
    ]
    while len(cases) < 30:
        R = rng.randint(1, 3)
        C = rng.randint(1, 3)
        grid = [[rng.randint(0, 7) for _ in range(C)] for _ in range(R)]
        cells = [(i, j) for i in range(R) for j in range(C)]
        forbidden = [list(cell) for cell in rng.sample(cells, rng.randint(0, min(2, len(cells))))]
        cases.append((grid, forbidden, rng.choice([0, 1]), rng.randint(0, 7)))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        R = C = 40
        grid = [[rng.randint(0, 255) for _ in range(C)] for _ in range(R)]
        cells = [(i, j) for i in range(R) for j in range(C) if (i, j) not in ((0, 0), (R - 1, C - 1))]
        forbidden = [list(cell) for cell in rng.sample(cells, 50)]
        cases.append((grid, forbidden, rng.choice([0, 1]), rng.choice([0, 7, 31])))
    return cases
