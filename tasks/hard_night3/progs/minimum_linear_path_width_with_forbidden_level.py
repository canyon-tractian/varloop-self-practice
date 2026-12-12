import random

SPEC = '''
minimum_linear_path_width_with_forbidden_level(grid, start, goal, forbidden_levels)

Return the minimum possible value of the maximum vertex cost over all valid paths from start to goal, or None if no valid path exists.

Definitions:
- grid is a nonempty list of m lists of n integers. grid[r][c] is the cost of cell (r, c), 0-based.
- start and goal are (r, c) cells inside grid. A path moves only down (r+1, c) or right (r, c+1).
- level(r, c) = r + c. parity(r, c) = level(r, c) % 2.
- forbidden_levels is a list containing zero or more parities from {0, 1}. A cell whose parity is in forbidden_levels may not be visited.
- The cost of a path is the maximum grid[r][c] over all cells visited by the path.
- Return an integer, or None when start or goal is invalid, start is not componentwise <= goal, or no valid path exists.

Input limits:
- 1 <= m, n <= 160.
- 0 <= grid[r][c] <= 10^9.
- forbidden_levels is a subset of [0, 1].
- A correct solution must handle the largest sizes in about one second.

Worked example:
grid = [[2, 9], [8, 3]]
start = (0, 0)
goal = (1, 1)
forbidden_levels = []
The two paths have costs:
- (0,0) -> (0,1) -> (1,1): max(2, 9, 3) = 9
- (0,0) -> (1,0) -> (1,1): max(2, 8, 3) = 8
Return 8.
'''

ENTRY = "minimum_linear_path_width_with_forbidden_level"

def brute(grid, start, goal, forbidden_levels):
    try:
        m = len(grid)
        n = len(grid[0]) if m else 0
    except Exception:
        return None
    if m == 0 or n == 0:
        return None
    sr, sc = start
    gr, gc = goal
    if not (0 <= sr < m and 0 <= sc < n and 0 <= gr < m and 0 <= gc < n):
        return None
    if sr > gr or sc > gc:
        return None
    forbidden = set(forbidden_levels)
    best = None

    def parity(r, c):
        return (r + c) % 2

    def dfs(r, c, max_cost):
        nonlocal best
        if parity(r, c) in forbidden:
            return
        max_cost = max(max_cost, grid[r][c])
        if (r, c) == (gr, gc):
            if best is None or max_cost < best:
                best = max_cost
            return
        if r < gr:
            dfs(r + 1, c, max_cost)
        if c < gc:
            dfs(r, c + 1, max_cost)

    dfs(sr, sc, 0)
    return best

def gen_small(rng):
    return [
        ([[5]], (0, 0), (0, 0), []),
        ([[7]], (0, 0), (0, 0), [0]),
        ([[9]], (0, 0), (0, 0), [1]),
        ([[3, 4]], (0, 0), (0, 1), []),
        ([[3, 4]], (0, 0), (0, 1), [1]),
        ([[3, 4]], (0, 0), (0, 1), [0]),
        ([[0, 0], [0, 0]], (0, 0), (1, 1), []),
        ([[0, 100], [100, 0]], (0, 0), (1, 1), []),
        ([[0, 5], [7, 0]], (0, 0), (1, 1), []),
        ([[0, 5], [7, 0]], (0, 0), (1, 1), [1]),
        ([[0, 5], [7, 0]], (0, 0), (1, 1), [0]),
        ([[0, 5], [7, 0]], (0, 0), (0, 1), [1]),
        ([[0, 5], [7, 0]], (0, 0), (1, 1), [1]),
        ([[0, 0, 0], [0, 0, 0], [0, 0, 0]], (0, 0), (2, 2), []),
        ([[0, 0, 0], [0, 100, 0], [0, 0, 0]], (0, 0), (2, 2), []),
        ([[0, 50, 0]], (0, 0), (0, 2), []),
        ([[0, 50, 0]], (0, 0), (0, 2), [1]),
        ([[0, 50, 0]], (0, 0), (0, 2), [0]),
        ([[0, 10, 20, 0]], (0, 0), (0, 3), []),
        ([[0, 10, 20, 0]], (0, 0), (0, 3), [1]),
        ([[0, 0, 0], [0, 0, 9]], (0, 0), (1, 2), []),
        ([[0, 9, 0], [0, 0, 0]], (0, 0), (1, 2), []),
        ([[0, 9, 0], [0, 0, 0]], (0, 0), (1, 2), [1]),
        ([[1, 1, 1], [1, 1, 1], [1, 1, 1]], (0, 0), (2, 2), [1]),
        ([[1, 1, 1], [1, 1, 1], [1, 1, 1]], (0, 0), (1, 1), [0]),
        ([[1, 1, 1], [1, 1, 1], [1, 1, 1]], (0, 0), (1, 0), [1]),
        ([[1, 1, 1], [1, 1, 1], [1, 1, 1]], (0, 0), (0, 2), [1]),
        ([[1, 1, 1], [1, 1, 1], [1, 1, 1]], (0, 0), (2, 0), [1]),
        ([[2, 2, 2, 2], [2, 2, 2, 2], [2, 2, 2, 2], [2, 2, 2, 2]], (0, 0), (3, 3), []),
        ([[0, 0, 0, 0], [0, 100, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]], (0, 0), (3, 3), []),
    ]

def gen_large(rng):
    tuples = []
    for i in range(3):
        m = n = 160
        grid = [[rng.randint(0, 1000) for _ in range(n)] for _ in range(m)]
        start = (0, 0)
        goal = (m - 1, n - 1)
        if i == 0:
            forbidden = []
        elif i == 1:
            forbidden = [1]
        else:
            forbidden = [0, 1]
        tuples.append((grid, start, goal, forbidden))
    return tuples
