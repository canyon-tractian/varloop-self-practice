SPEC = '''
Count monotone paths from the top-left corner to the bottom-right corner of a grid.

Signature:
count_grid_monotone_paths_with_forbidden_parity(rows, cols, forbidden)

Parameters:
- rows and cols are integers, 1 <= rows, cols <= 400.
- forbidden is a rows-by-cols list of lists of integers 0 or 1. forbidden[i][j] is the parity of the number of steps taken to reach cell (i, j) that is forbidden.

Moves from cell (i, j):
- right to (i, j + 1) if j + 1 < cols,
- down to (i + 1, j) if i + 1 < rows,
- down-right to (i + 1, j + 1) if i + 1 < rows and j + 1 < cols.

A path starts at (0, 0) with 0 steps and ends at (rows - 1, cols - 1). For every visited cell, including the start and the end, let p be the parity (0 even, 1 odd) of the number of steps taken to reach that cell. The path is valid only if p != forbidden[i][j] for every visited cell. Return the number of valid paths modulo 10^9 + 7.

Input size limits: rows and cols may be as large as 400. The solution must handle the largest inputs in about a second.

Worked example:
count_grid_monotone_paths_with_forbidden_parity(1, 3, [[1, 0, 1]]) == 1
The only path is (0, 0) -> (0, 1) -> (0, 2). Step counts to the cells are 0, 1, 2, with parities 0, 1, 0. The forbidden parities are 1, 0, 1, so no visited cell is forbidden.
'''

ENTRY = "count_grid_monotone_paths_with_forbidden_parity"

def brute(rows, cols, forbidden):
    MOD = 10 ** 9 + 7

    def rec(i, j, steps):
        if steps % 2 == forbidden[i][j]:
            return 0
        if i == rows - 1 and j == cols - 1:
            return 1
        total = 0
        for di, dj in ((0, 1), (1, 0), (1, 1)):
            ni, nj = i + di, j + dj
            if ni < rows and nj < cols:
                total += rec(ni, nj, steps + 1)
        return total

    return rec(0, 0, 0) % MOD

def gen_small(rng):
    cases = [
        (1, 1, [[0]]),
        (1, 1, [[1]]),
        (1, 2, [[1, 0]]),
        (1, 2, [[1, 1]]),
        (1, 2, [[0, 1]]),
        (1, 3, [[1, 0, 1]]),
        (2, 1, [[1], [0]]),
        (2, 1, [[1], [1]]),
        (2, 1, [[0], [1]]),
        (2, 2, [[1, 0], [0, 1]]),
        (2, 2, [[1, 1], [1, 1]]),
        (2, 2, [[0, 0], [0, 0]]),
        (2, 2, [[1, 0], [1, 0]]),
        (2, 2, [[0, 1], [1, 0]]),
        (3, 3, [[1, 0, 1], [0, 1, 0], [1, 0, 1]]),
        (3, 3, [[1, 1, 1], [1, 1, 1], [1, 1, 1]]),
        (3, 3, [[0, 0, 0], [0, 0, 0], [0, 0, 0]]),
        (4, 4, [[1, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, 1]]),
        (4, 4, [[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]]),
        (4, 4, [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]),
    ]
    while len(cases) < 30:
        r = rng.randint(1, 3)
        c = rng.randint(1, 3)
        f = [[rng.randint(0, 1) for _ in range(c)] for _ in range(r)]
        cases.append((r, c, f))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        r = 400
        c = 400
        f = [[rng.randint(0, 1) for _ in range(c)] for _ in range(r)]
        cases.append((r, c, f))
    return cases
