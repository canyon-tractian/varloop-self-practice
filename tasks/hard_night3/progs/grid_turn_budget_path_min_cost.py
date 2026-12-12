SPEC = '''
grid_turn_budget_path_min_cost(grid, start, goal, max_turns)

Find the minimum-cost monotone path from start to goal in a grid.

Rules:
- grid is a nonempty list of equal-length lists of integer cell weights.
- start and goal are (row, col) tuples with 0 <= row < len(grid), 0 <= col < len(grid[0]).
- The path moves only right (same row, increasing col) or down (increasing row, same col).
- The cost of a path is the sum of weights of all cells visited, including start and goal.
- A turn is a change from moving right to moving down, or from moving down to moving right.
- The path may contain at most max_turns turns. max_turns is a nonnegative integer.
- Return the minimum path cost as an integer/float, or None if no valid path exists.
- Input size limits: grids up to 100 x 100, max_turns at most 2, weights are integers. A correct solution must handle the largest inputs in about one second.

Worked example:
grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
start = (0, 0)
goal = (2, 2)
max_turns = 1
Returns 21, achieved by cells (0, 0), (0, 1), (0, 2), (1, 2), (2, 2): cost 1 + 2 + 3 + 6 + 9 = 21.
'''

ENTRY = "grid_turn_budget_path_min_cost"


def brute(grid, start, goal, max_turns):
    if not grid:
        return None
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    r0, c0 = start
    r1, c1 = goal
    if max_turns < 0:
        return None
    if r0 < 0 or c0 < 0 or r1 >= rows or c1 >= cols:
        return None
    if r0 > r1 or c0 > c1:
        return None

    best = None

    def rec(r, c, last_dir, turns, cost):
        nonlocal best
        if r == r1 and c == c1:
            if best is None or cost < best:
                best = cost
            return
        for dr, dc, direction in ((0, 1, "R"), (1, 0, "D")):
            nr, nc = r + dr, c + dc
            if nr > r1 or nc > c1:
                continue
            new_turns = turns
            if last_dir is not None and direction != last_dir:
                new_turns += 1
            if new_turns > max_turns:
                continue
            rec(nr, nc, direction, new_turns, cost + grid[nr][nc])

    rec(r0, c0, None, 0, grid[r0][c0])
    return best


def gen_small(rng):
    cases = [
        ([[5]], (0, 0), (0, 0), 0),
        ([[1, 2, 3]], (0, 0), (0, 2), 0),
        ([[1], [2], [3]], (0, 0), (2, 0), 0),
        ([[1, 2], [3, 4]], (0, 0), (1, 1), 0),
        ([[1, 2], [3, 4]], (0, 0), (1, 1), 1),
        ([[1, 2], [2, 1]], (0, 0), (1, 1), 1),
        ([[-100, -50], [-10, -20]], (0, 0), (1, 1), 1),
        ([[7, 8, 9], [6, 5, 4], [3, 2, 1]], (0, 0), (2, 2), 2),
    ]
    while len(cases) < 25:
        h = rng.randint(1, 4)
        w = rng.randint(1, 4)
        grid = [[rng.randint(-20, 20) for _ in range(w)] for _ in range(h)]
        cases.append((grid, (0, 0), (h - 1, w - 1), rng.randint(0, 2)))
    return cases


def gen_large(rng):
    cases = []
    for max_turns in (2, 1, 2):
        grid = [[rng.randint(-1000, 1000) for _ in range(100)] for _ in range(100)]
        cases.append((grid, (0, 0), (99, 99), max_turns))
    return cases
