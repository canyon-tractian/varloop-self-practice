import random

SPEC = '''
binary_search_escape_floor(grid, source, target)

grid is a list of m lists of n integers, where each integer is either 0 (passage) or 1 (wall).
source and target are (row, col) tuples whose cells are 0.
A move changes one cell to an orthogonally adjacent cell with value 0.
Return the minimum number of moves needed to go from source to target, or -1 if no path exists.
If source equals target, return 0.

Limits: 1 <= m, n <= 200. The solution must handle the largest sizes in about a second.

Worked example:
grid = [[0, 0, 0],
        [1, 1, 0],
        [0, 0, 0]]
source = (0, 0)
target = (2, 2)
Returns 4, via (0, 0) -> (0, 1) -> (0, 2) -> (1, 2) -> (2, 2).
'''

ENTRY = "binary_search_escape_floor"


def brute(grid, source, target):
    if not grid:
        return -1
    m = len(grid)
    n = len(grid[0])
    if n == 0:
        return -1

    sr, sc = source
    tr, tc = target
    if (sr, sc) == (tr, tc):
        return 0

    visited = [[False for _ in range(n)] for _ in range(m)]
    best = [None]

    def dfs(r, c, moves):
        if (r, c) == (tr, tc):
            if best[0] is None or moves < best[0]:
                best[0] = moves
            return
        if best[0] is not None and moves + abs(tr - r) + abs(tc - c) >= best[0]:
            return
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 0 and not visited[nr][nc]:
                visited[nr][nc] = True
                dfs(nr, nc, moves + 1)
                visited[nr][nc] = False

    visited[sr][sc] = True
    dfs(sr, sc, 0)
    return -1 if best[0] is None else best[0]


def gen_small(rng):
    cases = [
        ([[0]], (0, 0), (0, 0)),
        ([[0, 0]], (0, 0), (0, 1)),
        ([[0], [0]], (0, 0), (1, 0)),
        ([[0, 0, 0]], (0, 0), (0, 2)),
        ([[0], [0], [0]], (0, 0), (2, 0)),
        ([[0, 0], [0, 0]], (0, 0), (1, 1)),
        ([[0, 1], [1, 0]], (0, 0), (1, 1)),
        ([[0, 0], [0, 1]], (1, 0), (0, 1)),
        ([[0, 0, 0], [0, 0, 0], [0, 0, 0]], (0, 0), (2, 2)),
        ([[0, 1, 0], [0, 0, 0], [0, 0, 0]], (0, 0), (0, 2)),
        ([[0, 1, 0], [1, 0, 1], [0, 1, 0]], (0, 0), (2, 2)),
        ([[0, 0, 0, 0], [1, 1, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0]], (0, 0), (3, 3)),
        ([[0, 0, 0], [1, 1, 0]], (0, 0), (1, 2)),
        ([[0, 0], [1, 0], [0, 0]], (0, 0), (2, 1)),
        ([[0, 0, 0, 0]], (0, 0), (0, 3)),
        ([[0], [0], [0], [0]], (0, 0), (3, 0)),
        ([[0, 0], [0, 0]], (0, 1), (1, 0)),
        ([[0, 0, 0], [0, 1, 0], [0, 0, 0]], (0, 0), (2, 2)),
        ([[0, 1, 0], [1, 0, 1], [0, 1, 0]], (0, 0), (2, 2)),
        ([[0, 0, 0], [0, 0, 0], [0, 0, 0]], (2, 2), (0, 0)),
        ([[0, 0, 0], [0, 0, 0], [0, 0, 0]], (1, 1), (1, 1)),
        ([[0, 0], [0, 0]], (0, 0), (0, 1)),
        ([[0, 0, 0], [0, 0, 0]], (0, 2), (1, 0)),
        ([[0, 1, 0], [0, 0, 0], [0, 0, 0]], (0, 0), (2, 2)),
        ([[0, 0, 0], [0, 1, 0], [0, 0, 0]], (0, 2), (2, 0)),
    ]

    for _ in range(12):
        m = rng.randint(1, 3)
        n = rng.randint(1, 3)
        grid = [[rng.randint(0, 1) for _ in range(n)] for _ in range(m)]
        zeros = [(r, c) for r in range(m) for c in range(n) if grid[r][c] == 0]
        if not zeros:
            continue
        source = rng.choice(zeros)
        target = rng.choice(zeros)
        cases.append((grid, source, target))

    return cases


def gen_large(rng):
    size = 200

    grid1 = [[0 for _ in range(size)] for _ in range(size)]

    grid2 = [[0 for _ in range(size)] for _ in range(size)]
    for r in range(size):
        if r != 100:
            grid2[r][99] = 1

    grid3 = [[0 for _ in range(size)] for _ in range(size)]
    for _ in range(500):
        r = rng.randrange(size)
        c = rng.randrange(size)
        if (r, c) != (0, 0) and (r, c) != (size - 1, size - 1):
            grid3[r][c] = 1

    return [
        (grid1, (0, 0), (size - 1, size - 1)),
        (grid2, (0, 0), (size - 1, size - 1)),
        (grid3, (0, 0), (size - 1, size - 1)),
    ]
