SPEC = '''
shortest_withdrawal_path_on_grid_with_capacity(h, w, cap, direction_cost, designated, start)

Find the minimum-cost path from `start` to any designated cell in an h by w grid.

Input:
- `h` and `w` are positive integers.
- `cap` is an h by w list of nonnegative integers. `cap[i][j]` is the cost added when a path enters cell `(i, j)`.
- `direction_cost` is a list of four nonnegative integers in the order [up, down, left, right]. Moving in direction `k` costs `direction_cost[k]`.
- `designated` is a list of unique `[i, j]` cells where withdrawal is allowed. Only designated cells may be the final cell of a path.
- `start` is a `[i, j]` cell.

Rules:
- A path moves from a cell to an adjacent cell: up, down, left, or right.
- A path may not revisit a cell.
- The cost of a path is the sum of `direction_cost[direction]` for every move plus the sum of `cap[i][j]` for every cell entered, including the final cell. The start cell itself adds no `cap` cost.
- The path must end at a designated cell. Non-designated cells may be passed through but cannot be the final cell.
- If `start` is designated, the cost is 0.
- If no designated cell is reachable, return -1.
- Return only the minimum cost as an integer.

Input size limits:
- `1 <= h, w <= 150`.
- `0 <= cap[i][j] <= 10**9`.
- `0 <= direction_cost[k] <= 10**9`.
- `designated` contains unique valid cells.
- The solution must handle the largest sizes in about one second.

Worked example:
`shortest_withdrawal_path_on_grid_with_capacity(2, 2, [[1, 2], [3, 4]], [10, 20, 30, 40], [[1, 1]], [0, 0])`
returns `66`.
One optimal path is `(0, 0) -> (0, 1) -> (1, 1)`: `40 + cap[0][1] + 20 + cap[1][1] = 40 + 2 + 20 + 4 = 66`.
'''

ENTRY = "shortest_withdrawal_path_on_grid_with_capacity"

def brute(h, w, cap, direction_cost, designated, start):
    if h <= 0 or w <= 0:
        return -1
    designated_set = set(tuple(cell) for cell in designated)
    start_cell = tuple(start)
    if start_cell in designated_set:
        return 0

    moves = [(-1, 0, 0), (1, 0, 1), (0, -1, 2), (0, 1, 3)]
    visited = [[False for _ in range(w)] for _ in range(h)]
    visited[start_cell[0]][start_cell[1]] = True
    best = [None]

    def dfs(i, j, cost):
        if (i, j) in designated_set:
            if best[0] is None or cost < best[0]:
                best[0] = cost
            return
        for di, dj, direction in moves:
            ni, nj = i + di, j + dj
            if 0 <= ni < h and 0 <= nj < w and not visited[ni][nj]:
                visited[ni][nj] = True
                dfs(ni, nj, cost + direction_cost[direction] + cap[ni][nj])
                visited[ni][nj] = False

    dfs(start_cell[0], start_cell[1], 0)
    return -1 if best[0] is None else best[0]

def gen_small(rng):
    cases = [
        (1, 1, [[3]], [1, 2, 3, 4], [[0, 0]], [0, 0]),
        (1, 1, [[3]], [1, 2, 3, 4], [], [0, 0]),
        (1, 2, [[0, 0]], [0, 0, 0, 0], [[0, 1]], [0, 0]),
        (2, 1, [[0], [0]], [0, 0, 0, 0], [[1, 0]], [0, 0]),
        (2, 2, [[1, 2], [3, 4]], [10, 20, 30, 40], [[1, 1]], [0, 0]),
        (2, 2, [[0, 0], [0, 0]], [5, 5, 5, 5], [[0, 1], [1, 0]], [0, 0]),
        (2, 2, [[9, 0], [0, 9]], [1, 1, 1, 1], [[1, 1]], [0, 0]),
        (3, 3, [[0, 0, 0], [0, 0, 0], [0, 0, 0]], [1, 1, 1, 1], [[2, 2]], [0, 0]),
        (2, 2, [[5, 5], [5, 5]], [0, 0, 0, 0], [[1, 1]], [0, 0]),
        (1, 3, [[1, 2, 3]], [0, 0, 0, 7], [[0, 2]], [0, 0]),
        (3, 1, [[1], [2], [3]], [7, 0, 0, 0], [[2, 0]], [0, 0]),
        (2, 2, [[0, 0], [0, 0]], [0, 0, 0, 0], [[0, 0], [1, 1]], [0, 0]),
        (2, 2, [[0, 0], [0, 0]], [0, 0, 0, 0], [[0, 1]], [0, 0]),
        (2, 2, [[4, 0], [0, 4]], [2, 2, 2, 2], [[1, 1]], [0, 0]),
    ]
    while len(cases) < 25:
        h = rng.randint(1, 2)
        w = rng.randint(1, 2)
        cap = [[rng.randint(0, 5) for _ in range(w)] for _ in range(h)]
        direction_cost = [rng.randint(0, 4) for _ in range(4)]
        designated = []
        for i in range(h):
            for j in range(w):
                if rng.random() < 0.35:
                    designated.append([i, j])
        start = [rng.randint(0, h - 1), rng.randint(0, w - 1)]
        cases.append((h, w, cap, direction_cost, designated, start))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        h = 150
        w = 150
        cap = [[rng.randint(0, 20) for _ in range(w)] for _ in range(h)]
        direction_cost = [rng.randint(1, 10) for _ in range(4)]
        designated = []
        for i in range(0, h, 17):
            for j in range(0, w, 19):
                if (i, j) != (0, 0) and rng.random() < 0.6:
                    designated.append([i, j])
        if not designated:
            designated.append([h - 1, w - 1])
        start = [0, 0]
        cases.append((h, w, cap, direction_cost, designated, start))
    return cases
