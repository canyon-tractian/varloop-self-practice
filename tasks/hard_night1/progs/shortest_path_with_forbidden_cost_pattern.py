SPEC = '''
shortest_path_with_forbidden_cost_pattern(grid, weights, forbidden)

grid and weights are rectangular lists of integers with the same dimensions. grid[r][c] is the cost label of cell (r, c). weights[r][c] is the nonnegative cost of entering cell (r, c). The start cell is (0, 0); its cost is not added. A path moves only one step to the right or one step down. Moving from cell u to adjacent cell v creates an edge with label grid[v] and cost weights[v]. The path cost is the sum of the costs of all cells entered after the start.

forbidden is a pair (a, b) of labels. A path is invalid if two consecutive edges have labels (a, b). Return the minimum possible path cost, or None if no valid path exists.

Limits: grid and weights have at most 120 rows and 120 columns. Labels are integers from 0 to 3. Weights are integers from 0 to 999. forbidden contains labels from 0 to 3. The solution must handle the largest sizes in about a second.

Worked example:
grid = [[0, 1, 2], [3, 4, 5]]
weights = [[0, 1, 2], [3, 4, 5]]
forbidden = (1, 2)
Valid paths include cost 10 via cells (0, 1), (1, 1), (1, 2), while the cost-8 path uses consecutive labels (1, 2) and is invalid. Return 10.
'''

ENTRY = "shortest_path_with_forbidden_cost_pattern"

def brute(grid, weights, forbidden):
    if not grid:
        return None
    n = len(grid)
    m = len(grid[0]) if grid[0] else 0
    if n == 0 or m == 0:
        return None
    if n == 1 and m == 1:
        return 0

    forbidden_pair = tuple(forbidden)
    best = [None]

    def rec(r, c, previous_label, cost):
        if r == n - 1 and c == m - 1:
            if best[0] is None or cost < best[0]:
                best[0] = cost
            return
        for dr, dc in ((0, 1), (1, 0)):
            nr, nc = r + dr, c + dc
            if nr >= n or nc >= m:
                continue
            label = grid[nr][nc]
            if previous_label is not None and (previous_label, label) == forbidden_pair:
                continue
            rec(nr, nc, label, cost + weights[nr][nc])

    rec(0, 0, None, 0)
    return best[0]

def gen_small(rng):
    def random_small():
        n = rng.randint(1, 4)
        m = rng.randint(1, 4)
        grid = [[rng.randint(0, 2) for _ in range(m)] for _ in range(n)]
        weights = [[rng.randint(0, 3) for _ in range(m)] for _ in range(n)]
        forbidden = (rng.randint(0, 2), rng.randint(0, 2))
        return grid, weights, forbidden

    cases = [
        ([], [], (0, 1)),
        ([[]], [[]], (0, 1)),
        ([[7]], [[100]], (7, 7)),
        ([[3, 4]], [[0, 9]], (4, 3)),
        ([[3, 4, 5]], [[0, 1, 2]], (4, 5)),
        ([[3, 4, 4]], [[0, 1, 2]], (4, 4)),
        ([[3, 4, 4]], [[0, 1, 2]], (4, 5)),
        ([[0, 1], [2, 3]], [[0, 1], [2, 3]], (1, 3)),
        ([[0, 1], [2, 3]], [[0, 5], [5, 0]], (9, 9)),
        ([[0, 1], [1, 2]], [[0, 1], [2, 3]], (1, 2)),
        ([[0, 1], [2, 3]], [[0, 0], [0, 0]], (1, 3)),
    ]
    cases.extend(random_small() for _ in range(22))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120
        m = 120
        grid = [[rng.randint(0, 3) for _ in range(m)] for _ in range(n)]
        weights = [[rng.randint(0, 999) for _ in range(m)] for _ in range(n)]
        forbidden = (rng.randint(0, 3), rng.randint(0, 3))
        cases.append((grid, weights, forbidden))
    return cases
