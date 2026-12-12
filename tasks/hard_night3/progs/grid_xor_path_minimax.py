import random

SPEC = '''
grid_xor_path_minimax(grid, target)

grid is a list of n rows, each a list of m integers. All cell labels are integers from 0 to 7. target is an integer from 0 to 7. n and m are at most 200.

A path starts at cell (0, 0), ends at cell (n - 1, m - 1), and moves only one cell to the right or one cell down. The XOR of a path is the bitwise XOR of the labels of all cells on the path, including the start and end cells. The maximum label of a path is the largest cell label on it.

Return the smallest possible maximum label among all paths whose XOR equals target. If no such path exists, return None.

Input limits: n, m <= 200; labels and target are in [0, 7]. A correct solution must handle the largest inputs in about one second.

Worked example:
grid = [[1, 2], [3, 4]]
target = 7
grid_xor_path_minimax(grid, target) == 4
'''

ENTRY = "grid_xor_path_minimax"


def brute(grid, target):
    if not grid:
        return None
    n = len(grid)
    m = len(grid[0]) if n else 0
    if m == 0:
        return None

    best = None

    def rec(i, j, xor, mx):
        nonlocal best
        if i == n - 1 and j == m - 1:
            if xor == target:
                if best is None or mx < best:
                    best = mx
            return
        for di, dj in ((0, 1), (1, 0)):
            ni, nj = i + di, j + dj
            if ni < n and nj < m:
                rec(ni, nj, xor ^ grid[ni][nj], max(mx, grid[ni][nj]))

    rec(0, 0, grid[0][0], grid[0][0])
    return best


def gen_small(rng):
    cases = [
        ([], 0),
        ([[]], 0),
        ([[5]], 5),
        ([[5]], 6),
        ([[0]], 0),
        ([[7]], 7),
        ([[7]], 0),
        ([[1, 1], [1, 1]], 1),
        ([[1, 1], [1, 1]], 0),
        ([[2, 2], [2, 2]], 2),
        ([[2, 2], [2, 2]], 0),
        ([[7, 7], [7, 7]], 7),
        ([[7, 7], [7, 7]], 0),
        ([[1, 2], [3, 4]], 7),
        ([[1, 2], [3, 4]], 6),
        ([[1, 2], [3, 4]], 0),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 3)
        m = rng.randint(1, 3)
        grid = [[rng.randint(0, 3) for _ in range(m)] for _ in range(n)]
        target = rng.randint(0, 3)
        cases.append((grid, target))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200
        m = 200
        grid = [[rng.randint(0, 7) for _ in range(m)] for _ in range(n)]
        target = rng.randint(0, 7)
        cases.append((grid, target))
    return cases
