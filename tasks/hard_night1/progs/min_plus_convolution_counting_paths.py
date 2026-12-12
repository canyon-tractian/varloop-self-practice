SPEC = '''
min_plus_convolution_counting_paths(grid, forbidden, mod)

You are given a nonempty rectangular grid of positive integer weights. A path starts at cell (0, 0), ends at cell (n - 1, m - 1), and moves only one step to the right or one step down. Cells listed in `forbidden` may not be visited. The cost of a path is the sum of the weights of every cell visited, including the start and end cells.

Return the number of minimum-cost paths from (0, 0) to (n - 1, m - 1), modulo `mod`. If the start or end cell is forbidden, or no valid path exists, return 0. `mod` is an integer at least 2.

Input limits:
- `grid` is a list of `n` lists, each of length `m`.
- `1 <= n, m <= 300`, and `n * m <= 90000`.
- Every grid weight is a positive integer.
- `forbidden` is a list of `[r, c]` pairs with valid coordinates, no duplicates, and not containing a cell outside the grid.
- `2 <= mod <= 1000000007`.
- A correct solution must handle the largest allowed inputs in about one second.

Worked example:
`min_plus_convolution_counting_paths([[1, 1], [1, 1]], [], 5)` returns `2`, because the two monotone paths have the same minimal cost and there are two of them.
'''

ENTRY = "min_plus_convolution_counting_paths"

def brute(grid, forbidden, mod):
    if not grid:
        return 0
    n = len(grid)
    m = len(grid[0]) if grid[0] else 0
    if n == 0 or m == 0:
        return 0
    forb = set((int(r), int(c)) for r, c in forbidden)
    if (0, 0) in forb or (n - 1, m - 1) in forb:
        return 0

    best = [None]
    count = [0]

    def rec(r, c, cost):
        if (r, c) in forb:
            return
        if r == n - 1 and c == m - 1:
            if best[0] is None or cost < best[0]:
                best[0] = cost
                count[0] = 1
            elif cost == best[0]:
                count[0] += 1
            return
        for dr, dc in ((0, 1), (1, 0)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < m and (nr, nc) not in forb:
                rec(nr, nc, cost + grid[nr][nc])

    rec(0, 0, grid[0][0])
    if best[0] is None:
        return 0
    return count[0] % mod

def gen_small(rng):
    cases = [
        ([[5]], [], 3),
        ([[1, 2, 3]], [], 4),
        ([[1], [2], [3]], [], 5),
        ([[1, 1], [1, 1]], [], 5),
        ([[1, 2], [3, 4]], [], 10),
        ([[1, 2], [3, 4]], [[0, 0]], 7),
        ([[1, 2], [3, 4]], [[1, 1]], 7),
        ([[1, 2], [3, 4]], [[0, 1]], 7),
        ([[2, 2], [2, 2]], [[0, 1], [1, 0]], 6),
        ([[1, 100], [100, 1]], [[0, 1], [1, 0]], 2),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[1, 1]], 3),
        ([[9, 9, 9], [9, 9, 9], [9, 9, 9]], [[1, 1]], 8),
        ([[1, 2, 3, 4]], [[0, 1]], 5),
        ([[1, 2, 3, 4]], [[0, 2]], 5),
        ([[1, 2, 3, 4]], [[0, 3]], 5),
        ([[1, 2, 3, 4]], [[0, 0]], 5),
        ([[1, 2, 3, 4]], [[0, 1], [0, 2]], 5),
        ([[1, 2, 3, 4]], [], 2),
        ([[1, 2, 3, 4]], [], 1000000007),
        ([[1, 2, 3, 4]], [], 2),
        ([[1, 2], [3, 4], [5, 6]], [[1, 0]], 4),
        ([[1, 2], [3, 4], [5, 6]], [[0, 1], [1, 0]], 4),
        ([[1, 2], [3, 4], [5, 6]], [[1, 1]], 4),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[0, 1], [1, 0]], 4),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[1, 1], [0, 2]], 4),
    ]
    for _ in range(25):
        n = rng.randint(1, 4)
        m = rng.randint(1, 4)
        grid = [[rng.randint(1, 5) for _ in range(m)] for _ in range(n)]
        forbidden = []
        for i in range(n):
            for j in range(m):
                if rng.random() < 0.15:
                    forbidden.append([i, j])
        mod = rng.randint(2, 9)
        cases.append((grid, forbidden, mod))
    return cases

def gen_large(rng):
    cases = []
    for n, m in ((300, 300), (240, 250), (180, 300)):
        grid = [[rng.randint(1, 9) for _ in range(m)] for _ in range(n)]
        candidates = [
            (i, j)
            for i in range(n)
            for j in range(m)
            if (i, j) not in ((0, 0), (n - 1, m - 1))
        ]
        k = min(len(candidates), 80)
        forbidden = [list(cell) for cell in rng.sample(candidates, k)]
        mod = rng.choice([2, 1000000007, 998244353])
        cases.append((grid, forbidden, mod))
    return cases
