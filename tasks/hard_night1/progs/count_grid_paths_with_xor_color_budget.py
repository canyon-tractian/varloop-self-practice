SPEC = '''count_grid_paths_with_xor_color_budget(n, m, h_colors, v_colors, budget, parity)

Count monotone paths from cell (0, 0) to cell (n - 1, m - 1) in an n by m grid. A path moves only right or down.

Inputs:
- n and m are integers with 1 <= n, m <= 80.
- h_colors is a list of n rows, each of length m - 1. h_colors[i][j] is the color of the horizontal edge between (i, j) and (i, j + 1).
- v_colors is a list of n - 1 rows, each of length m. v_colors[i][j] is the color of the vertical edge between (i, j) and (i + 1, j).
- Every color is an integer from 0 to 15 inclusive.
- budget is an integer from 0 to n + m - 2 inclusive.
- parity is either 0 or 1.

For a path, let used be the number of traversed edges whose color is nonzero. Let xor_parity be the parity of the xor of all traversed edge colors; equivalently, the xor of (color & 1) over traversed edges.

Return the exact integer number of monotone paths from (0, 0) to (n - 1, m - 1) such that used <= budget and xor_parity == parity. Do not return a modulo value.

Worked example:
count_grid_paths_with_xor_color_budget(2, 2, [[1], [2]], [[3, 4]], 2, 1)
returns 2.
The two paths are right-then-down with colors 1 and 4, and down-then-right with colors 3 and 2. Both use 2 nonzero edges and have xor parity 1.
'''

ENTRY = "count_grid_paths_with_xor_color_budget"

def brute(n, m, h_colors, v_colors, budget, parity):
    count = 0

    def dfs(i, j, used, xor_parity):
        nonlocal count
        if i == n - 1 and j == m - 1:
            if used <= budget and xor_parity == parity:
                count += 1
            return
        if j + 1 < m:
            c = h_colors[i][j]
            dfs(i, j + 1, used + (0 if c == 0 else 1), xor_parity ^ (c & 1))
        if i + 1 < n:
            c = v_colors[i][j]
            dfs(i + 1, j, used + (0 if c == 0 else 1), xor_parity ^ (c & 1))

    dfs(0, 0, 0, 0)
    return count

def gen_small(rng):
    return [
        (1, 1, [], [], 0, 0),
        (1, 1, [], [], 0, 1),
        (1, 2, [[3]], [], 0, 1),
        (1, 2, [[3]], [], 1, 1),
        (1, 2, [[2]], [], 0, 0),
        (1, 2, [[0]], [], 0, 0),
        (1, 3, [[1, 2]], [], 1, 1),
        (1, 3, [[1, 0]], [], 1, 1),
        (1, 3, [[2, 2]], [], 2, 0),
        (2, 1, [[], []], [[1]], 1, 1),
        (2, 1, [[], []], [[2]], 1, 0),
        (2, 2, [[1], [2]], [[3, 4]], 1, 1),
        (2, 2, [[1], [2]], [[3, 4]], 2, 1),
        (2, 2, [[0], [0]], [[0, 0]], 0, 0),
        (2, 2, [[0], [0]], [[0, 0]], 0, 1),
        (2, 2, [[1], [1]], [[1, 1]], 1, 0),
        (2, 2, [[1], [1]], [[1, 1]], 2, 0),
        (2, 2, [[1], [1]], [[1, 1]], 2, 1),
        (3, 2, [[1], [3], [5]], [[7, 8], [9, 10]], 2, 0),
        (3, 2, [[0], [0], [0]], [[0, 0], [0, 0]], 0, 0),
        (3, 2, [[1], [0], [1]], [[0, 1], [1, 0]], 2, 1),
        (2, 3, [[1, 2], [3, 4]], [[5, 6, 7]], 2, 0),
        (2, 3, [[1, 2], [3, 4]], [[5, 6, 7]], 3, 1),
        (3, 3, [[1, 2], [3, 4], [5, 6]], [[7, 8, 9], [10, 11, 12]], 4, 0),
        (3, 3, [[0, 0], [0, 0], [0, 0]], [[0, 0, 0], [0, 0, 0]], 0, 0),
        (3, 3, [[1, 1], [1, 1], [1, 1]], [[1, 1, 1], [1, 1, 1]], 4, 1),
        (4, 1, [[], [], [], []], [[1], [2], [3]], 2, 1),
        (1, 4, [[1, 2, 3]], [], 2, 1),
        (2, 2, [[15], [15]], [[15, 15]], 2, 1),
        (3, 3, [[15, 14], [13, 12], [11, 10]], [[9, 8, 7], [6, 5, 4]], 4, 0),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 80
        m = 80
        h_colors = [[rng.randrange(16) for _ in range(m - 1)] for _ in range(n)]
        v_colors = [[rng.randrange(16) for _ in range(m)] for _ in range(n - 1)]
        budget = rng.randrange(0, n + m - 1)
        parity = rng.randrange(2)
        cases.append((n, m, h_colors, v_colors, budget, parity))
    return cases
