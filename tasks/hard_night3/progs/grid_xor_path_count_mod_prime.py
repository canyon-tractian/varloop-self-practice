import random

SPEC = '''
grid_xor_path_count_mod_prime(grid, target, mod)

Count, modulo the prime `mod`, the number of monotone paths from the top-left cell to the bottom-right cell of a rectangular grid.

Rules:
- `grid` is a list of rows; every row is a list of byte values (integers 0-255). All rows have the same length.
- A path starts at cell (0, 0), ends at cell (len(grid) - 1, len(grid[0]) - 1), and moves only right or down.
- The path's byte value is the XOR of the values of all cells visited, including both the start and the end.
- Return the number of paths whose byte value equals `target`, modulo `mod`.
- `target` is an integer 0-255. `mod` is a prime.
- If `grid` is empty, return 0.
- Input limits: at most 120 rows and 120 columns, cell values 0-255, target 0-255, and `mod` a prime up to 1000000007. A correct solution must handle the largest inputs in about one second.

Worked example:
grid = [[1, 2], [3, 4]]
target = 7
mod = 2
The two paths are:
- right then down: cells 1, 2, 4, XOR = 1 ^ 2 ^ 4 = 7
- down then right: cells 1, 3, 4, XOR = 1 ^ 3 ^ 4 = 6
So the answer is 1.
'''

ENTRY = "grid_xor_path_count_mod_prime"


def brute(grid, target, mod):
    if not grid:
        return 0
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    if cols == 0:
        return 0

    count = 0

    def rec(i, j, x):
        nonlocal count
        if i == rows - 1 and j == cols - 1:
            if x == target:
                count += 1
            return
        for di, dj in ((0, 1), (1, 0)):
            ni, nj = i + di, j + dj
            if 0 <= ni < rows and 0 <= nj < cols:
                rec(ni, nj, x ^ grid[ni][nj])

    rec(0, 0, grid[0][0])
    return count % mod


def gen_small(rng):
    primes = [2, 3, 5, 7, 11, 13, 1000000007]
    tuples = [
        ([], 0, 2),
        ([[0]], 0, 2),
        ([[255]], 255, 2),
        ([[255]], 0, 2),
        ([[1, 2]], 3, 2),
        ([[1], [2]], 3, 2),
        ([[1, 2, 4]], 7, 2),
        ([[1], [2], [4]], 7, 2),
        ([[1, 2], [3, 4]], 7, 2),
        ([[1, 2], [3, 4]], 6, 2),
        ([[1, 2], [3, 4]], 5, 2),
        ([[0, 0], [0, 0]], 0, 2),
        ([[5, 5], [5, 5]], 5, 2),
        ([[255, 255], [255, 255]], 255, 2),
        ([[1, 2, 3], [4, 5, 6]], 0, 3),
    ]
    while len(tuples) < 30:
        r = rng.randint(1, 3)
        c = rng.randint(1, 3)
        grid = [[rng.randint(0, 255) for _ in range(c)] for _ in range(r)]
        target = rng.randint(0, 255)
        mod = rng.choice(primes)
        tuples.append((grid, target, mod))
    return tuples


def gen_large(rng):
    mod = 1000000007
    tuples = []
    for _ in range(3):
        grid = [[rng.randint(0, 255) for _ in range(120)] for _ in range(120)]
        target = rng.randint(0, 255)
        tuples.append((grid, target, mod))
    return tuples
