import random

SPEC = '''
lexicographic_grid_path_xor(grid, forbidden, target)

Given an n by m grid of integer labels, a list of forbidden [row, col] cells, and an integer target,
find a path from the top-left cell (0, 0) to the bottom-right cell (n - 1, m - 1).
The path may move only one cell to the right or one cell down. Forbidden cells may not be used.
The xor of the labels on the cells of the path must equal target.

Return the lexicographically smallest path as a list of [row, col] coordinates.
Paths are compared by their coordinate lists, comparing element by element.
If no valid path exists, return None.

Input limits:
- 1 <= n, m <= 150
- 0 <= grid[r][c] <= 255
- 0 <= target <= 255
- forbidden contains at most 2000 [row, col] pairs
- The solution must handle the largest inputs in about one second.

Worked example:
grid = [[1, 2], [3, 4]]
forbidden = []
target = 7
returns [[0, 0], [0, 1], [1, 1]]
because that path has xor 1 ^ 2 ^ 4 = 7, and it is lexicographically smaller than [[0, 0], [1, 0], [1, 1]].
'''

ENTRY = "lexicographic_grid_path_xor"


def brute(grid, forbidden, target):
    if not grid:
        return None
    n = len(grid)
    m = len(grid[0]) if n else 0
    if n == 0 or m == 0:
        return None

    forb = set(tuple(cell) for cell in forbidden)
    start = (0, 0)
    end = (n - 1, m - 1)
    if start in forb or end in forb:
        return None

    best = None
    path = [start]

    def dfs(r, c, xor):
        nonlocal best
        if (r, c) == end:
            if xor == target:
                candidate = list(path)
                if best is None or candidate < best:
                    best = candidate
            return
        for dr, dc in ((0, 1), (1, 0)):
            nr, nc = r + dr, c + dc
            if nr >= n or nc >= m:
                continue
            if (nr, nc) in forb:
                continue
            path.append((nr, nc))
            dfs(nr, nc, xor ^ grid[nr][nc])
            path.pop()

    dfs(0, 0, grid[0][0])
    if best is None:
        return None
    return [[r, c] for r, c in best]


def gen_small(rng):
    cases = [
        ([], [], 0),
        ([[]], [], 0),
        ([[5]], [], 5),
        ([[5]], [], 6),
        ([[5]], [[0, 0]], 5),
        ([[1, 2]], [], 3),
        ([[1], [2]], [], 3),
        ([[1, 2], [3, 4]], [], 7),
        ([[1, 2], [3, 4]], [], 6),
        ([[1, 2], [3, 4]], [[0, 1]], 7),
        ([[1, 2], [3, 4]], [[1, 0]], 6),
        ([[255, 255], [255, 255]], [], 0),
        ([[255, 255], [255, 255]], [], 255),
        ([[0, 0, 0], [0, 0, 0]], [], 0),
        ([[1, 1], [1, 1]], [], 1),
        ([[1, 1], [1, 1]], [], 0),
        ([[7, 8, 9], [10, 11, 12]], [[0, 1]], 7 ^ 10 ^ 11),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[1, 1]], 0),
        ([[9, 8], [7, 6]], [[0, 0]], 0),
        ([[9, 8], [7, 6]], [[1, 1]], 0),
        ([[1, 2, 3, 4]], [], 1 ^ 2 ^ 3 ^ 4),
        ([[1], [2], [3], [4]], [], 1 ^ 2 ^ 3 ^ 4),
        ([[4, 5], [6, 7]], [[0, 1], [1, 0]], 0),
        ([[2, 4], [6, 8]], [[0, 1]], 2 ^ 6 ^ 8),
        ([[3, 1], [2, 5]], [[1, 0]], 3 ^ 1 ^ 5),
    ]

    for _ in range(10):
        n = rng.randint(1, 3)
        m = rng.randint(1, 3)
        grid = [[rng.randint(0, 255) for _ in range(m)] for _ in range(n)]
        forbidden = []
        for r in range(n):
            for c in range(m):
                if (r, c) not in ((0, 0), (n - 1, m - 1)) and rng.random() < 0.15:
                    forbidden.append([r, c])
        cases.append((grid, forbidden, rng.randint(0, 255)))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150
        m = 150
        grid = [[rng.randint(0, 255) for _ in range(m)] for _ in range(n)]
        forbidden = []
        forbidden_set = set()
        while len(forbidden_set) < 300:
            r = rng.randint(0, n - 1)
            c = rng.randint(0, m - 1)
            if (r, c) in ((0, 0), (n - 1, m - 1)):
                continue
            forbidden_set.add((r, c))
        forbidden = [[r, c] for r, c in forbidden_set]
        target = rng.randint(0, 255)
        cases.append((grid, forbidden, target))
    return cases
