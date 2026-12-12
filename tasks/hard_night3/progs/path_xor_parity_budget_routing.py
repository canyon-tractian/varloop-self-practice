import random

SPEC = '''
path_xor_parity_budget_routing(grid, start, goal, budget, parity_target, forbidden)

Find a minimum-cost simple path from start to goal on a grid.

Arguments:
- grid: list of equal-length rows of ints, each 0 or 1. grid[r][c] = 1 means a toggle gate at cell (r, c).
- start and goal: (row, col) tuples inside grid.
- budget: nonnegative integer, maximum number of toggles allowed.
- parity_target: 0 or 1, required final parity.
- forbidden: list of (row, col) cells that may not be entered.

Rules:
- Moves are 4-neighbor moves. A path may not revisit a cell.
- Entering a cell with gate 1 toggles parity and consumes 1 budget. The start cell's gate is not counted. Entering goal counts if goal's gate is 1.
- Parity is the xor of the gate values of all entered cells after start.
- A path is valid iff it does not enter a forbidden cell, uses at most budget toggles, and ends with parity equal to parity_target.
- Cost is number of moves + 2 * number of toggles.
- Return the minimum valid cost, or -1 if no valid path exists. If start or goal is forbidden, return -1.

Limits:
- grid up to 60 x 60, values 0/1.
- budget up to 3, parity_target in {0, 1}, forbidden up to 200 cells.
- The largest cases must be solvable in about a second.

Worked example:
grid = [[0, 1], [1, 0]]
start = (0, 0), goal = (1, 1), budget = 1, parity_target = 1, forbidden = []
returns 4: one valid path is (0, 0) -> (0, 1) -> (1, 1), with 2 moves and 1 toggle, cost 2 + 2 = 4.
'''

ENTRY = "path_xor_parity_budget_routing"


def brute(grid, start, goal, budget, parity_target, forbidden):
    if not grid:
        return -1
    n = len(grid)
    m = len(grid[0]) if n else 0
    forbidden = set(forbidden)
    if start in forbidden or goal in forbidden:
        return -1

    best = None
    visited = set([start])

    def rec(r, c, toggles, parity, cost):
        nonlocal best
        if (r, c) == goal:
            if toggles <= budget and parity == parity_target:
                if best is None or cost < best:
                    best = cost
            return
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if not (0 <= nr < n and 0 <= nc < m):
                continue
            cell = (nr, nc)
            if cell in visited or cell in forbidden:
                continue
            gate = grid[nr][nc]
            new_toggles = toggles + gate
            if new_toggles > budget:
                continue
            new_parity = parity ^ gate
            visited.add(cell)
            rec(nr, nc, new_toggles, new_parity, cost + 1 + 2 * gate)
            visited.remove(cell)

    rec(start[0], start[1], 0, 0, 0)
    return -1 if best is None else best


def gen_small(rng):
    tuples = [
        ([[0]], (0, 0), (0, 0), 0, 0, []),
        ([[0]], (0, 0), (0, 0), 0, 1, []),
        ([[1]], (0, 0), (0, 0), 0, 0, []),
        ([[0, 0]], (0, 0), (0, 1), 0, 0, []),
        ([[0, 1]], (0, 0), (0, 1), 0, 1, []),
        ([[0, 1]], (0, 0), (0, 1), 1, 1, []),
        ([[0, 1]], (0, 0), (0, 1), 1, 0, []),
        ([[1, 0]], (0, 0), (0, 1), 1, 0, []),
        ([[0, 0]], (0, 0), (0, 1), 0, 0, [(0, 1)]),
        ([[0, 0]], (0, 0), (0, 1), 0, 0, [(0, 0)]),
        ([[0, 1], [1, 0]], (0, 0), (1, 1), 1, 1, []),
        ([[0, 1], [1, 0]], (0, 0), (1, 1), 1, 0, []),
        ([[0, 1], [1, 1]], (0, 0), (1, 1), 2, 0, []),
        ([[1, 1], [1, 1]], (0, 0), (1, 1), 2, 0, []),
        ([[1, 1], [1, 1]], (0, 0), (1, 1), 1, 0, []),
        ([[0, 0, 0], [0, 1, 0], [0, 0, 0]], (0, 0), (2, 2), 1, 1, []),
        ([[0, 0, 0], [0, 1, 0], [0, 0, 0]], (0, 0), (2, 2), 0, 0, []),
        ([[0, 0, 0], [0, 1, 0], [0, 0, 0]], (0, 0), (2, 2), 0, 1, []),
        ([[0, 0], [0, 0]], (0, 0), (1, 1), 0, 0, [(0, 1), (1, 0)]),
        ([[0, 1], [0, 0]], (0, 0), (1, 1), 1, 1, []),
        ([[0, 1], [0, 0]], (0, 0), (1, 1), 0, 0, []),
        ([[0, 0, 0], [0, 0, 0]], (0, 0), (1, 2), 0, 0, []),
    ]
    while len(tuples) < 25:
        n = rng.choice([1, 2])
        m = rng.choice([1, 2, 3])
        grid = [[rng.randint(0, 1) for _ in range(m)] for _ in range(n)]
        start = (0, 0)
        goal = (n - 1, m - 1)
        budget = rng.choice([0, 1])
        parity_target = rng.randint(0, 1)
        forbidden = []
        if n * m > 2 and rng.random() < 0.35:
            cell = (rng.randrange(n), rng.randrange(m))
            if cell not in (start, goal):
                forbidden = [cell]
        tuples.append((grid, start, goal, budget, parity_target, forbidden))
    return tuples


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 60
        m = 60
        grid = [[rng.randint(0, 1) for _ in range(m)] for _ in range(n)]
        start = (0, 0)
        goal = (n - 1, m - 1)
        budget = rng.choice([1, 2, 3])
        parity_target = rng.randint(0, 1)
        forbidden_set = set()
        while len(forbidden_set) < 80:
            cell = (rng.randrange(n), rng.randrange(m))
            if cell in (start, goal):
                continue
            forbidden_set.add(cell)
        cases.append((grid, start, goal, budget, parity_target, list(forbidden_set)))
    return cases
