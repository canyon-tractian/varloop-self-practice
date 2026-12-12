SPEC = '''
min_cost_path_forbidden_xor_label(grid, forbidden)

Find a minimum-cost monotone path from the top-left cell to the bottom-right cell of a grid.

Grid representation:
- grid is a list of rows; each row is a list of cells.
- Each cell is a tuple (right, down).
- right is None for the last column, otherwise a tuple (cost, label).
- down is None for the last row, otherwise a tuple (cost, label).
- cost is an integer in [1, 9].
- label is an integer in [0, 4095].
- Moves are only right or down.

For a path, compute:
- total cost = sum of edge costs.
- xor label = xor of edge labels.

The path is valid only if its xor label is not in forbidden.

Return the minimum total cost over all valid paths, or -1 if no valid path exists.

Limits:
- rows and cols are between 1 and 22.
- labels are between 0 and 4095.
- costs are between 1 and 9.
- forbidden is a list of labels, size at most 128.
- The three largest cases must be solved in about one second total.

Worked example:
grid = [[((2,1),(3,2)), (None,None)]]
forbidden = []
returns 2

grid = [[((2,1),(3,2)), (None,None)]]
forbidden = [1]
returns -1
'''

ENTRY = "min_cost_path_forbidden_xor_label"

def brute(grid, forbidden):
    forb = set(forbidden)
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    if rows == 0 or cols == 0:
        return -1

    best = None

    def rec(i, j, xor, cost):
        nonlocal best
        if i == rows - 1 and j == cols - 1:
            if xor not in forb:
                if best is None or cost < best:
                    best = cost
            return
        right, down = grid[i][j]
        if right is not None:
            rc, rl = right
            rec(i, j + 1, xor ^ rl, cost + rc)
        if down is not None:
            dc, dl = down
            rec(i + 1, j, xor ^ dl, cost + dc)

    rec(0, 0, 0, 0)
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        ([], []),
        ([[(None, None)]], []),
        ([[(None, None)]], [0]),
        ([[((5, 3), None), (None, None)]], []),
        ([[((5, 3), None), (None, None)]], [3]),
        ([[(None, (4, 2))], [(None, None)]], []),
        ([[(None, (4, 2))], [(None, None)]], [2]),
        ([[((1, 1), (2, 2)), ((3, 4), (5, 6))],
          [((7, 8), (9, 10)), (None, None)]], []),
        ([[((1, 1), (1, 2)), ((1, 3), (1, 4))],
          [((1, 5), (1, 6)), (None, None)]], [0]),
        ([[((9, 7), (8, 6)), ((7, 5), (6, 4))],
          [((5, 3), (4, 2)), (None, None)]], [7, 6, 5, 4, 3, 2, 1, 0]),
    ]
    for _ in range(22):
        r = rng.randint(1, 2)
        c = rng.randint(1, 2)
        grid = []
        for i in range(r):
            row = []
            for j in range(c):
                right = None if j == c - 1 else (rng.randint(1, 5), rng.randint(0, 7))
                down = None if i == r - 1 else (rng.randint(1, 5), rng.randint(0, 7))
                row.append((right, down))
            grid.append(row)
        forb = [rng.randint(0, 7) for _ in range(rng.randint(0, 3))]
        cases.append((grid, forb))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        r = 22
        c = 22
        grid = []
        for i in range(r):
            row = []
            for j in range(c):
                right = None if j == c - 1 else (rng.randint(1, 9), rng.randint(0, 4095))
                down = None if i == r - 1 else (rng.randint(1, 9), rng.randint(0, 4095))
                row.append((right, down))
            grid.append(row)
        forb = list(rng.sample(range(4096), 80))
        cases.append((grid, forb))
    return cases
