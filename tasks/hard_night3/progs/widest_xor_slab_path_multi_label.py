import random

SPEC = '''
widest_xor_slab_path_multi_label(grid, forbidden, start, end)

You are given a rectangular grid of xor labels. Cells may move only one step to the right or one step down. A cell whose label is present in `forbidden` is unusable. `start` and `end` are valid cell coordinates `(row, col)`.

For adjacent cells `u` and `v`, define the edge xor as `grid[u] XOR grid[v]`. For a path, define its cost as the maximum edge xor over all edges on the path. Return the minimum possible cost over all monotone paths from `start` to `end`, or `-1` if no such path exists. If `start == end`, return `0` when that cell is usable, otherwise `-1`.

Input limits: `grid` is `n x m` with `1 <= n, m <= 180`; labels are integers in `0..255`; `forbidden` contains at most `256` distinct labels from `0..255`; `start` and `end` are valid coordinates. All three large test cases must be solved in about one second total.

Worked example:
grid = [[1, 2], [3, 4]]
forbidden = []
start = (0, 0)
end = (1, 1)

Path via (0, 1): edges 1^2 = 3 and 2^4 = 6, cost 6.
Path via (1, 0): edges 1^3 = 2 and 3^4 = 7, cost 7.

Return 6.
'''

ENTRY = "widest_xor_slab_path_multi_label"


def brute(grid, forbidden, start, end):
    if not grid or not grid[0]:
        return -1
    n = len(grid)
    m = len(grid[0])
    forbidden_set = set(forbidden)

    def valid(cell):
        r, c = cell
        return 0 <= r < n and 0 <= c < m and grid[r][c] not in forbidden_set

    if not valid(start) or not valid(end):
        return -1
    if start == end:
        return 0

    best = None

    def dfs(r, c, max_xor):
        nonlocal best
        if (r, c) == end:
            if best is None or max_xor < best:
                best = max_xor
            return
        for dr, dc in ((0, 1), (1, 0)):
            nr, nc = r + dr, c + dc
            if nr >= n or nc >= m:
                continue
            if grid[nr][nc] in forbidden_set:
                continue
            edge = grid[r][c] ^ grid[nr][nc]
            dfs(nr, nc, max(max_xor, edge))

    dfs(start[0], start[1], 0)
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        ([], [], (0, 0), (0, 0)),
        ([[5]], [], (0, 0), (0, 0)),
        ([[5]], [5], (0, 0), (0, 0)),
        ([[3, 5]], [], (0, 0), (0, 1)),
        ([[3], [5]], [], (0, 0), (1, 0)),
        ([[1, 2], [3, 4]], [], (0, 0), (1, 1)),
        ([[1, 2], [3, 4]], [2], (0, 0), (1, 1)),
        ([[7, 7], [7, 7]], [], (0, 0), (1, 1)),
        ([[0, 255], [255, 0]], [255], (0, 0), (1, 1)),
        ([[9, 1, 9], [1, 9, 1], [9, 1, 9]], [1], (0, 0), (2, 2)),
        ([[4, 4, 4], [4, 4, 4]], [4], (0, 0), (1, 2)),
        ([[2, 3, 4], [5, 6, 7]], [6], (0, 0), (1, 2)),
    ]
    for _ in range(22):
        n = rng.randint(1, 3)
        m = rng.randint(1, 3)
        grid = [[rng.randint(0, 15) for _ in range(m)] for _ in range(n)]
        forbidden = [rng.randint(0, 15) for _ in range(rng.randint(0, 3))]
        cases.append((grid, forbidden, (0, 0), (n - 1, m - 1)))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 180
        m = 180
        grid = [[rng.randint(0, 249) for _ in range(m)] for _ in range(n)]
        forbidden = [250, 251, 252, 253, 254, 255]
        cases.append((grid, forbidden, (0, 0), (n - 1, m - 1)))
    return cases
