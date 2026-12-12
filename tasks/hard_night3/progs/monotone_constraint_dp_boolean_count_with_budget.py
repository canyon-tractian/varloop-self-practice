import random

SPEC = '''
monotone_constraint_dp_boolean_count_with_budget(grid, forbidden, budget, parity)

Count monotone paths from cell (0, 0) to cell (n - 1, m - 1) on a nonempty rectangular grid of 0/1 values.
A path moves only right (same row, column + 1) or down (row + 1, same column).
It may not visit any cell listed in `forbidden`.
Let `ones` be the number of visited cells whose value is 1, including the start and finish cells.
Let `par` be the XOR of the values of all visited cells, including the start and finish cells.
Return the number of valid paths modulo 1000000007.

Rules:
- `grid` is a list of `n` rows, each with `m` integers, all 0 or 1.
- `forbidden` is a list of [row, col] cells that are illegal.
- `budget` is an integer with 0 <= budget <= 30.
- `parity` is 0 or 1.
- A path is valid iff `ones <= budget` and `par == parity`.
- If the start or finish cell is forbidden, return 0.
- Input limits: 1 <= n, m <= 150, 0 <= budget <= 30, parity in {0, 1}.
- The solution must handle the largest inputs in about one second.

Worked example:
grid = [[0, 1], [1, 0]], forbidden = [], budget = 1, parity = 1
The two monotone paths are:
- right then down: values 0, 1, 0: ones = 1, parity = 1
- down then right: values 0, 1, 0: ones = 1, parity = 1
Return 2.
'''

ENTRY = "monotone_constraint_dp_boolean_count_with_budget"


def brute(grid, forbidden, budget, parity):
    MOD = 1000000007
    if not grid:
        return 0
    n = len(grid)
    m = len(grid[0]) if n else 0
    if n == 0 or m == 0:
        return 0
    forbidden_set = set(tuple(cell) for cell in forbidden)
    if (0, 0) in forbidden_set or (n - 1, m - 1) in forbidden_set:
        return 0

    count = 0

    def rec(r, c, ones, par):
        nonlocal count
        if r == n - 1 and c == m - 1:
            if ones <= budget and par == parity:
                count = (count + 1) % MOD
            return
        for dr, dc in ((0, 1), (1, 0)):
            nr, nc = r + dr, c + dc
            if nr >= n or nc >= m:
                continue
            if (nr, nc) in forbidden_set:
                continue
            v = grid[nr][nc]
            rec(nr, nc, ones + v, par ^ v)

    rec(0, 0, grid[0][0], grid[0][0])
    return count


def gen_small(rng):
    cases = [
        ([[0]], [], 0, 0),
        ([[1]], [], 0, 1),
        ([[1]], [], 1, 1),
        ([[0, 1]], [], 1, 1),
        ([[0, 1]], [], 0, 1),
        ([[0], [1]], [], 1, 1),
        ([[0, 1], [1, 0]], [], 1, 1),
        ([[0, 1], [1, 0]], [], 1, 0),
        ([[0, 1], [1, 0]], [[0, 1]], 1, 1),
        ([[1, 1], [1, 1]], [], 4, 0),
        ([[1, 1], [1, 1]], [], 3, 0),
        ([[0, 0], [0, 0]], [], 0, 0),
        ([[0, 0], [0, 0]], [], 0, 1),
        ([[0, 1, 0]], [], 1, 1),
        ([[0, 1, 0]], [], 0, 1),
        ([[0], [1], [0]], [], 1, 1),
        ([[0, 1], [0, 1]], [], 2, 0),
        ([[0, 1], [0, 1]], [[1, 1]], 2, 0),
        ([[1, 0], [0, 1]], [], 2, 0),
        ([[0, 1, 1], [1, 1, 0]], [], 3, 1),
    ]
    for _ in range(30):
        n = rng.randint(1, 3)
        m = rng.randint(1, 3)
        grid = [[rng.randint(0, 1) for _ in range(m)] for _ in range(n)]
        forbidden = []
        for r in range(n):
            for c in range(m):
                if (r, c) not in ((0, 0), (n - 1, m - 1)) and rng.random() < 0.15:
                    forbidden.append([r, c])
        budget = rng.randint(0, n * m)
        parity = rng.randint(0, 1)
        cases.append((grid, forbidden, budget, parity))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150
        m = 150
        grid = [[rng.randint(0, 1) for _ in range(m)] for _ in range(n)]
        forbidden = []
        budget = rng.randint(15, 25)
        parity = rng.randint(0, 1)
        cases.append((grid, forbidden, budget, parity))
    return cases
