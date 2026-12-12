SPEC = '''
grid_cell_parity_gate_min_cost(grid, costs, forbidden, parity)

Return the minimum nonnegative cost of a monotone path from the top-left cell (0, 0) to the bottom-right cell (rows - 1, cols - 1), using only right and down moves.

Inputs:
- grid: a list of rows, each row a list of strings. Each cell is "A" (allow gate), "T" (toggle gate), or "#" (blocked).
- costs: a list of rows of nonnegative integers with the same dimensions as grid. The cost of a path is the sum of costs of every cell entered, including the start and goal cells.
- forbidden: a list of (row, col, p) tuples, where p is 0 or 1. A path is invalid if, at any cell (row, col), the parity of toggled gates on the path up to and including that cell equals p.
- parity: the requested final parity, 0 or 1. The parity of a cell is the number of "T" cells on the path from the start through that cell, modulo 2.

The path must end at the bottom-right cell with final parity equal to parity. Return the minimum path cost, or -1 if no valid path exists.

Limits:
- 1 <= rows, cols <= 300.
- costs are integers from 0 to 9.
- forbidden has at most 1000 tuples.
- The solution must handle the largest sizes in about a second.

Worked example:
grid = [["A", "T"], ["T", "A"]]
costs = [[1, 2], [3, 4]]
forbidden = []
parity = 1
The right-then-down path enters (0, 0) "A" cost 1 parity 0, (0, 1) "T" cost 2 parity 1, and (1, 1) "A" cost 4 parity 1, total cost 7. The down-then-right path totals 8. Return 7.
'''

ENTRY = "grid_cell_parity_gate_min_cost"

def brute(grid, costs, forbidden, parity):
    if not grid:
        return -1
    m = len(grid)
    n = len(grid[0]) if m else 0
    if n == 0:
        return -1
    forb = set((int(r), int(c), int(p)) for r, c, p in forbidden)
    best = None

    def rec(r, c, cost, p):
        nonlocal best
        if grid[r][c] == "#":
            return
        p = p ^ (1 if grid[r][c] == "T" else 0)
        cost += costs[r][c]
        if (r, c, p) in forb:
            return
        if r == m - 1 and c == n - 1:
            if p == parity:
                if best is None or cost < best:
                    best = cost
            return
        for dr, dc in ((0, 1), (1, 0)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n:
                rec(nr, nc, cost, p)

    rec(0, 0, 0, 0)
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        ([], [], [], 0),
        ([["A"]], [[5]], [], 0),
        ([["T"]], [[5]], [], 1),
        ([["T"]], [[5]], [], 0),
        ([["#"]], [[5]], [], 0),
        ([["A", "A"]], [[1, 2]], [], 0),
        ([["A", "T"]], [[1, 2]], [], 1),
        ([["A", "T"]], [[1, 2]], [], 0),
        ([["A", "T"], ["T", "A"]], [[1, 2], [3, 4]], [], 1),
        ([["A", "T"], ["T", "A"]], [[1, 2], [3, 4]], [(0, 1, 1)], 1),
        ([["A", "T"], ["T", "A"]], [[1, 2], [3, 4]], [(1, 0, 1)], 1),
        ([["A", "T"], ["T", "A"]], [[1, 2], [3, 4]], [(0, 0, 0)], 0),
        ([["A", "T"], ["T", "A"]], [[1, 2], [3, 4]], [(1, 1, 1)], 1),
        ([["A", "T"], ["T", "A"]], [[1, 2], [3, 4]], [(1, 1, 1)], 0),
        ([["A", "A"], ["A", "A"]], [[0, 0], [0, 0]], [], 0),
        ([["T", "T"], ["T", "T"]], [[1, 1], [1, 1]], [], 0),
        ([["T", "T"], ["T", "T"]], [[1, 1], [1, 1]], [], 1),
        ([["A", "T", "A"]], [[2, 3, 4]], [], 1),
        ([["A", "T", "A"]], [[2, 3, 4]], [(0, 1, 1)], 1),
        ([["A", "T", "A"]], [[2, 3, 4]], [(0, 1, 0)], 1),
        ([["A", "T"], ["A", "T"]], [[1, 2], [3, 4]], [], 0),
        ([["A", "T"], ["A", "T"]], [[1, 2], [3, 4]], [], 1),
        ([["A", "T"], ["A", "T"]], [[1, 2], [3, 4]], [(1, 1, 0)], 0),
        ([["A", "T"], ["A", "T"]], [[1, 2], [3, 4]], [(1, 1, 0)], 1),
        ([["A", "T"], ["A", "T"]], [[1, 2], [3, 4]], [(1, 1, 1)], 1),
    ]
    for _ in range(12):
        r = rng.randint(1, 3)
        c = rng.randint(1, 3)
        grid = [[rng.choice(["A", "T", "#"]) for _ in range(c)] for _ in range(r)]
        costs = [[rng.randint(0, 3) for _ in range(c)] for _ in range(r)]
        forb = []
        for _ in range(rng.randint(0, 3)):
            forb.append((rng.randint(0, r - 1), rng.randint(0, c - 1), rng.randint(0, 1)))
        cases.append((grid, costs, forb, rng.randint(0, 1)))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        r, c = 300, 300
        grid = [[rng.choice(["A", "T"]) for _ in range(c)] for _ in range(r)]
        costs = [[rng.randint(0, 9) for _ in range(c)] for _ in range(r)]
        forb = [(rng.randint(0, r - 1), rng.randint(0, c - 1), rng.randint(0, 1)) for _ in range(500)]
        cases.append((grid, costs, forb, rng.randint(0, 1)))
    return cases
