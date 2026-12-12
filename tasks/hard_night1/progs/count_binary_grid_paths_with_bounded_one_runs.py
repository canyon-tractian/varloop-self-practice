import random

SPEC = '''
count_binary_grid_paths_with_bounded_one_runs(grid, target_xor, max_run)

Given a binary grid `grid` of size m by n, a target XOR `target_xor`, and a maximum consecutive-1 run length `max_run`, count monotone paths from the top-left cell to the bottom-right cell satisfying both constraints.

Rules:
- A path starts at cell (0, 0) and ends at cell (m - 1, n - 1).
- From a cell, a path may move only to the adjacent cell directly below or the adjacent cell directly to the right.
- The XOR of the binary values of all cells visited along the path, including the start and end cells, must equal `target_xor`.
- The sequence of cell values along the path must not contain more than `max_run` consecutive 1s.
- `target_xor` is 0 or 1. `max_run` is a nonnegative integer.
- If `grid` is empty, return 0.
- Return the number of valid paths modulo 1,000,000,007.

Input size limits:
- 0 <= m, n <= 200
- 0 <= max_run <= 3
- target_xor in {0, 1}
- The solution must handle the largest sizes in about a second.

Worked example:
- grid = [[0, 1], [1, 0]]
- target_xor = 1
- max_run = 1
- returns 2
'''

ENTRY = "count_binary_grid_paths_with_bounded_one_runs"


def brute(grid, target_xor, max_run):
    MOD = 1_000_000_007
    if not grid or not grid[0]:
        return 0
    m = len(grid)
    n = len(grid[0])

    count = 0

    def rec(i, j, xor, run):
        nonlocal count
        if i == m - 1 and j == n - 1:
            if xor == target_xor:
                count = (count + 1) % MOD
            return
        for di, dj in ((1, 0), (0, 1)):
            ni, nj = i + di, j + dj
            if ni >= m or nj >= n:
                continue
            v = grid[ni][nj]
            nrun = run + 1 if v == 1 else 0
            if nrun > max_run:
                continue
            rec(ni, nj, xor ^ v, nrun)

    v0 = grid[0][0]
    run0 = 1 if v0 == 1 else 0
    xor0 = v0
    if run0 > max_run:
        return 0
    rec(0, 0, xor0, run0)
    return count


def gen_small(rng):
    cases = [
        ([], 0, 1),
        ([[]], 0, 1),
        ([[0]], 0, 1),
        ([[1]], 1, 1),
        ([[1]], 0, 1),
        ([[1]], 1, 0),
        ([[0, 0]], 0, 1),
        ([[0, 1]], 1, 1),
        ([[1, 1]], 0, 1),
        ([[1, 1]], 0, 2),
        ([[1, 1]], 1, 2),
        ([[0, 1, 1]], 0, 2),
        ([[0, 1, 1]], 1, 2),
        ([[1, 0, 1]], 0, 1),
        ([[1, 0, 1]], 1, 1),
        ([[1, 1, 0]], 0, 1),
        ([[1, 1, 0]], 0, 2),
        ([[0, 0, 0]], 1, 5),
        ([[0, 0, 0]], 0, 5),
        ([[1], [1]], 0, 2),
        ([[1], [1]], 0, 1),
        ([[1], [0]], 1, 1),
        ([[0], [1]], 1, 1),
        ([[1, 0], [0, 1]], 0, 1),
        ([[1, 1], [1, 1]], 0, 1),
        ([[1, 1], [1, 1]], 1, 3),
        ([[0, 1], [1, 0]], 1, 1),
    ]
    for _ in range(10):
        m = rng.randint(1, 3)
        n = rng.randint(1, 3)
        grid = [[rng.randint(0, 1) for _ in range(n)] for _ in range(m)]
        cases.append((grid, rng.randint(0, 1), rng.randint(0, 2)))
    return cases


def gen_large(rng):
    random_grid = [[rng.randint(0, 1) for _ in range(200)] for _ in range(200)]
    checkerboard = [[(i + j) % 2 for j in range(200)] for i in range(200)]
    stripes = [[1 if j % 2 == 0 else 0 for j in range(200)] for _ in range(200)]
    return [
        (random_grid, 0, 2),
        (checkerboard, 0, 1),
        (stripes, 1, 1),
    ]
