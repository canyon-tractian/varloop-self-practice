SPEC = '''
bounded_xor_run_count_grid(grid, K)

You are given a rectangular binary grid `grid` of size `m x n` (0/1 values).
A path starts at cell `(0, 0)` and ends at cell `(m - 1, n - 1)`.
From cell `(i, j)`:
  - if `grid[i][j] == 0`, the only move is to `(i + 1, j)` when `i + 1 < m`;
  - if `grid[i][j] == 1`, the only move is to `(i - 1, j + 1)` when `i - 1 >= 0` and `j + 1 < n`.

A path may visit several cells in the same column. For each column `j`, let `col_xor[j]` be the bitwise XOR of the values of all cells visited in column `j` by the path.
As the path moves from column `j` to column `j + 1`, the column XOR may change. Count the number of adjacent column boundaries `j -> j + 1` for which `col_xor[j] != col_xor[j + 1]`.
Return the number of distinct top-left-to-bottom-right paths whose number of such column-XOR changes is at most `K`.

Rules:
  - `grid` is rectangular; values are exactly 0 and 1.
  - `K` is an integer with `0 <= K <= 5`.
  - Empty grids have no path and return 0.
  - If `K < 0`, return 0.
  - Return a Python integer; do not take a modulo.
  - Input limits: `1 <= m, n <= 100`, `0 <= K <= 5`.
  - A solution must handle the largest sizes in about one second.

Worked example:
  grid = [[0, 0],
          [1, 0]]
  K = 1
  The only path is `(0, 0) -> (1, 0) -> (0, 1) -> (1, 1)`.
  Column 0 is visited as values `0, 1`, so `col_xor[0] = 1`.
  Column 1 is visited as values `0, 0`, so `col_xor[1] = 0`.
  There is 1 column-XOR change, which is at most `K = 1`, so the return value is `1`.
'''

ENTRY = "bounded_xor_run_count_grid"

def brute(grid, K):
    if K < 0:
        return 0
    if not grid:
        return 0
    m = len(grid)
    n = len(grid[0]) if m else 0
    if m == 0 or n == 0:
        return 0

    def moves(i, j):
        v = grid[i][j]
        if v == 0:
            if i + 1 < m:
                yield (i + 1, j)
        elif v == 1:
            if i - 1 >= 0 and j + 1 < n:
                yield (i - 1, j + 1)

    count = 0
    visited = [[] for _ in range(n)]

    def dfs(i, j):
        nonlocal count
        visited[j].append(grid[i][j])
        if (i, j) == (m - 1, n - 1):
            col_xors = []
            for jj in range(n):
                x = 0
                for v in visited[jj]:
                    x ^= v
                col_xors.append(x)
            changes = 0
            for jj in range(n - 1):
                if col_xors[jj] != col_xors[jj + 1]:
                    changes += 1
            if changes <= K:
                count += 1
            visited[j].pop()
            return
        for ni, nj in moves(i, j):
            dfs(ni, nj)
        visited[j].pop()

    dfs(0, 0)
    return count

def gen_small(rng):
    manual = [
        ([], 0),
        ([[]], 0),
        ([[0]], 0),
        ([[1]], 0),
        ([[0]], -1),
        ([[0, 0]], 0),
        ([[1, 0]], 0),
        ([[0], [0]], 0),
        ([[1], [0]], 0),
        ([[0], [1]], 0),
        ([[0, 0], [1, 0]], 0),
        ([[0, 0], [1, 0]], 1),
        ([[0, 0], [1, 0]], 2),
        ([[0, 1], [1, 0]], 1),
        ([[1, 1], [0, 0]], 0),
        ([[0, 0], [0, 1]], 1),
        ([[0, 1], [0, 1]], 2),
        ([[1, 0], [0, 1]], 1),
    ]
    tuples = [([list(row) for row in g], k) for g, k in manual]
    while len(tuples) < 30:
        m = rng.choice([1, 2, 3])
        n = rng.choice([1, 2, 3])
        g = [[rng.randint(0, 1) for _ in range(n)] for _ in range(m)]
        k = rng.randint(0, 2)
        tuples.append((g, k))
    return tuples

def gen_large(rng):
    tuples = []
    for k in (0, 2, 4):
        m = 100
        n = 100
        g = [[rng.randint(0, 1) for _ in range(n)] for _ in range(m)]
        tuples.append((g, k))
    return tuples
