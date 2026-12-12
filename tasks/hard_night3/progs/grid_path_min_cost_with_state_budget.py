SPEC = '''
grid_path_min_cost_with_state_budget(grid, start, end, forbidden, budget)

Grid path problem.

grid is a list of rows. Each cell is [cost, state], where cost is an integer from 0 to 9 and state is 0 or 1.
start and end are [row, col].
forbidden is a list of [row, col, state] entries that may not be used.
budget is an integer from 0 to 3.

A path moves from a cell to an adjacent cell (up, down, left, or right).
The cost of a path is the sum of the costs of destination cells only; the start cell cost is not paid.
The state of the path at a cell is the state of that cell.
A state change occurs when moving to an adjacent cell whose state differs from the previous cell's state.
The path may contain at most budget state changes.
Return the minimum possible path cost, or -1 if no valid path exists.

Limits: 1 <= rows, cols <= 160, budget 0..3, forbidden length at most 2000.
The largest inputs must be solvable in about one second.

Worked example:
grid = [[[1, 0], [2, 0]], [[3, 1], [4, 0]]]
start = [0, 0]
end = [1, 1]
forbidden = []
budget = 1
Return 6.
One optimal path is (0, 0) -> (0, 1) -> (1, 1), paying 2 + 4 = 6 and making no state changes.
'''

ENTRY = "grid_path_min_cost_with_state_budget"


def brute(grid, start, end, forbidden, budget):
    try:
        m = len(grid)
        n = len(grid[0]) if m else 0
    except Exception:
        return -1
    if m == 0 or n == 0:
        return -1

    sr, sc = start
    er, ec = end
    if not (0 <= sr < m and 0 <= sc < n and 0 <= er < m and 0 <= ec < n):
        return -1

    forbidden_set = set()
    for item in forbidden:
        try:
            r, c, s = item
        except Exception:
            continue
        if 0 <= r < m and 0 <= c < n:
            forbidden_set.add((r, c, s))

    def cell_ok(r, c):
        _, s = grid[r][c]
        return (r, c, s) not in forbidden_set

    if not cell_ok(sr, sc) or not cell_ok(er, ec):
        return -1
    if (sr, sc) == (er, ec):
        return 0

    visited = set([(sr, sc)])
    best = [None]

    def dfs(r, c, cost, changes, last_state):
        if (r, c) == (er, ec):
            if best[0] is None or cost < best[0]:
                best[0] = cost
            return
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if nr < 0 or nc < 0 or nr >= m or nc >= n:
                continue
            if (nr, nc) in visited:
                continue
            ncost, nstate = grid[nr][nc]
            if (nr, nc, nstate) in forbidden_set:
                continue
            nchanges = changes
            if nstate != last_state:
                nchanges += 1
                if nchanges > budget:
                    continue
            visited.add((nr, nc))
            dfs(nr, nc, cost + ncost, nchanges, nstate)
            visited.remove((nr, nc))

    dfs(sr, sc, 0, 0, grid[sr][sc][1])
    return -1 if best[0] is None else best[0]


def gen_small(rng):
    cases = [
        ([[[5, 0]]], [0, 0], [0, 0], [], 0),
        ([[[1, 0], [2, 1]]], [0, 0], [0, 1], [], 1),
        ([[[1, 0], [2, 1]]], [0, 0], [0, 1], [[0, 1, 1]], 1),
        ([[[1, 0], [2, 1]]], [0, 0], [0, 1], [], 0),
        ([[[1, 0], [2, 0]], [[3, 0], [4, 0]]], [0, 0], [1, 1], [], 0),
        ([[[1, 0], [2, 0]], [[3, 1], [4, 0]]], [0, 0], [1, 1], [], 1),
        ([[[1, 0], [2, 0]], [[3, 1], [4, 0]]], [0, 0], [1, 1], [[1, 1, 0]], 1),
        ([[[1, 0], [2, 0]], [[3, 1], [4, 0]]], [0, 0], [1, 1], [[0, 1, 0], [1, 0, 1]], 1),
        ([[[0, 0], [0, 1]], [[0, 1], [0, 0]]], [0, 0], [1, 1], [], 2),
        ([[[9, 1], [8, 1]], [[7, 1], [6, 1]]], [0, 0], [1, 1], [], 0),
        ([[[2, 1], [1, 1]], [[4, 1], [3, 1]]], [0, 0], [1, 1], [], 0),
        ([[[1, 0], [1, 1], [1, 0]]], [0, 0], [0, 2], [], 1),
    ]

    while len(cases) < 30:
        h = rng.choice([1, 2])
        w = rng.choice([2, 3])
        grid = [[[rng.randint(0, 3), rng.randint(0, 1)] for _ in range(w)] for _ in range(h)]
        start = [0, 0]
        end = [h - 1, w - 1]
        if h * w > 4:
            budget = rng.choice([0, 1])
        else:
            budget = rng.choice([0, 1, 2])
        forbidden = []
        for _ in range(rng.randint(0, 2)):
            r = rng.randrange(h)
            c = rng.randrange(w)
            s = rng.randint(0, 1)
            if (r, c) == (start[0], start[1]) or (r, c) == (end[0], end[1]):
                continue
            forbidden.append([r, c, s])
        cases.append((grid, start, end, forbidden, budget))

    return cases


def gen_large(rng):
    def make(forbidden_count):
        h = 160
        w = 160
        grid = [[[rng.randint(0, 9), 0] for _ in range(w)] for _ in range(h)]
        start = [0, 0]
        end = [h - 1, w - 1]
        forbidden = []
        for _ in range(forbidden_count):
            r = rng.randrange(h)
            c = rng.randrange(w)
            s = rng.randint(0, 1)
            if (r, c) == (start[0], start[1]) or (r, c) == (end[0], end[1]):
                continue
            forbidden.append([r, c, s])
        return (grid, start, end, forbidden, 3)

    return [make(1500), make(2000), make(1800)]
