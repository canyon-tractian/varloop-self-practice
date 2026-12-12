SPEC = '''
minimum_cost_path_binary(grid)

Given a nonempty rectangular grid of integers 0 and 1, return the minimum cost to move from the top-left cell to the bottom-right cell, or None if no valid path exists.

Rules:
- You may move from a cell to an orthogonally adjacent cell.
- Entering a cell with value 0 costs 0.
- Entering a cell with value 1 costs 1.
- A move from a 1 cell to another 1 cell is forbidden.
- The starting cell is not paid for.
- If the start and end cells are the same, the cost is 0.
- The grid is rectangular and contains only 0 and 1.

Input size limits:
- At most 500 rows and at most 500 columns.
- At most 250000 cells total.
- The solution must handle the largest sizes in about a second.

Worked example:
grid = [[0, 1], [1, 0]]
returns 1
Reason: the only ways to reach the bottom-right cell enter one 1 cell and then move to a 0 cell, so the minimum cost is 1.
'''

ENTRY = "minimum_cost_path_binary"


def brute(grid):
    if not grid:
        return None
    if any(len(row) == 0 for row in grid):
        return None
    m = len(grid)
    n = len(grid[0])
    if any(len(row) != n for row in grid):
        return None
    if m == 1 and n == 1:
        return 0

    best = [None]
    visited = [[False] * n for _ in range(m)]

    def dfs(r, c, cost):
        if r == m - 1 and c == n - 1:
            if best[0] is None or cost < best[0]:
                best[0] = cost
            return
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n and not visited[nr][nc]:
                if grid[r][c] == 1 and grid[nr][nc] == 1:
                    continue
                visited[nr][nc] = True
                dfs(nr, nc, cost + grid[nr][nc])
                visited[nr][nc] = False

    visited[0][0] = True
    dfs(0, 0, 0)
    return best[0]


def gen_small(rng):
    return [
        ([],),
        ([[0]],),
        ([[1]],),
        ([[0, 0]],),
        ([[1, 0]],),
        ([[0, 1]],),
        ([[1, 1]],),
        ([[0, 1, 0]],),
        ([[1, 0, 1]],),
        ([[0, 1, 1]],),
        ([[1, 0, 0]],),
        ([[0, 0, 1]],),
        ([[0, 1, 0, 1]],),
        ([[1, 0, 1, 0]],),
        ([[0, 0], [0, 0]],),
        ([[0, 1], [1, 0]],),
        ([[0, 1], [1, 1]],),
        ([[0, 0], [1, 0]],),
        ([[0, 1], [0, 1]],),
        ([[1, 0], [0, 1]],),
        ([[0, 1, 0], [0, 1, 0], [0, 1, 0]],),
        ([[0, 1], [1, 0], [0, 1]],),
        ([[0, 0, 0], [0, 1, 0], [0, 0, 0]],),
        ([[1, 1, 0], [0, 0, 0], [0, 0, 0]],),
        ([[0, 1, 1], [0, 0, 0], [0, 0, 0]],),
        ([[0, 1, 1], [0, 1, 0], [0, 0, 0]],),
        ([[0, 1], [1, 1], [0, 0]],),
        ([[1, 0, 0], [0, 0, 0], [0, 0, 1]],),
        ([[0, 0, 0], [0, 1, 0], [0, 0, 1]],),
        ([[0, 1, 0], [1, 0, 1], [0, 1, 0]],),
    ]


def gen_large(rng):
    cases = []
    for _ in range(3):
        grid = [
            [1 if rng.random() < 0.5 else 0 for _ in range(500)]
            for _ in range(500)
        ]
        cases.append((grid,))
    return cases
