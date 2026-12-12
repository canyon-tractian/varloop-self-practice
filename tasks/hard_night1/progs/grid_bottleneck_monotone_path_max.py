SPEC = '''
grid_bottleneck_monotone_path_max(grid)

Given a rectangular grid of integer cell costs, find the maximum bottleneck value of a monotone path from the top-left cell (0, 0) to the bottom-right cell (n-1, m-1).

- grid is a list of n rows, each row a list of m integers. It may be empty (no rows or a zero-length row). For nonempty input, n and m are at least 1 and all rows have length m.
- A monotone path starts at (0, 0), ends at (n-1, m-1), and moves only one cell to the right (same row, column + 1) or one cell down (row + 1, same column).
- The cost of an edge between adjacent cells u and v is min(grid[u], grid[v]). The bottleneck value of a path is the minimum edge cost over the edges used by the path; for a one-cell path it is grid[0][0]. Equivalently, it is the minimum grid value over all cells visited.
- Return the maximum bottleneck value over all monotone paths. If grid is empty, return None.
- Limits: for nonempty grids, 1 <= n, m <= 200 and 0 <= grid[i][j] <= 10^9. A correct solution must handle the largest grids in about a second.

Worked example: grid = [[4, 2], [3, 5]]. The two path bottlenecks are 2 (via (0, 1)) and 3 (via (1, 0)), so the function returns 3. An empty grid returns None.
'''

ENTRY = "grid_bottleneck_monotone_path_max"

def brute(grid):
    if not grid:
        return None
    if len(grid[0]) == 0:
        return None
    n = len(grid)
    m = len(grid[0])
    best = None

    def rec(i, j, cur_min):
        nonlocal best
        v = grid[i][j]
        if cur_min is None:
            cur_min = v
        else:
            cur_min = min(cur_min, v)
        if i == n - 1 and j == m - 1:
            if best is None or cur_min > best:
                best = cur_min
            return
        if j + 1 < m:
            rec(i, j + 1, cur_min)
        if i + 1 < n:
            rec(i + 1, j, cur_min)

    rec(0, 0, None)
    return best

def gen_small(rng):
    grids = [
        [],
        [[0]],
        [[10 ** 9]],
        [[5]],
        [[1, 2]],
        [[2, 1]],
        [[3, 3]],
        [[1, 2, 3]],
        [[3, 2, 1]],
        [[2, 2, 2]],
        [[1, 2], [3, 4]],
        [[4, 2], [3, 5]],
        [[5, 1, 4], [2, 6, 3], [7, 8, 9]],
        [[9, 8, 7], [6, 5, 4], [3, 2, 1]],
        [[1, 9, 1], [9, 1, 9], [1, 9, 1]],
        [[7, 7, 7], [7, 7, 7], [7, 7, 7]],
        [[0, 5, 0], [5, 0, 5], [0, 5, 0]],
        [[4, 4, 1], [4, 1, 4], [1, 4, 4]],
        [[2, 8, 2], [8, 2, 8], [2, 8, 2]],
        [[6, 6, 6], [6, 1, 6], [6, 6, 6]],
        [[1, 1, 2], [2, 2, 1], [1, 2, 1]],
        [[5, 5], [5, 5]],
        [[1, 1, 1], [1, 1, 1]],
        [[9, 8, 7, 6], [5, 4, 3, 2], [1, 0, 9, 8]],
        [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
    ]
    for _ in range(8):
        n = rng.randint(1, 3)
        m = rng.randint(1, 3)
        grids.append([[rng.randint(0, 9) for _ in range(m)] for _ in range(n)])
    return [(grid,) for grid in grids]

def gen_large(rng):
    n = 200
    m = 200
    random_grid = [[rng.randint(0, 10 ** 9) for _ in range(m)] for _ in range(n)]
    constant_grid = [[10 ** 9 for _ in range(m)] for _ in range(n)]
    increasing_grid = [[(i * m + j) % (10 ** 9 + 1) for j in range(m)] for i in range(n)]
    return [(random_grid,), (constant_grid,), (increasing_grid,)]
