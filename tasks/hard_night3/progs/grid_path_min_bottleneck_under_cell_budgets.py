import random

SPEC = '''
grid_path_min_bottleneck_under_cell_budgets(weights, budgets, start, finish)

You are given an m x n grid of nonnegative integer cell weights and a grid of nonnegative integer per-cell usage budgets. A path starts at `start`, ends at `finish`, and moves only to an adjacent cell in one of the four cardinal directions. Each cell may appear in the path at most `budgets[r][c]` times. The cost of a path is the maximum weight of the cells it uses, including `start` and `finish`. Return the minimum possible cost over all valid paths, or `None` if no valid path exists.

Input size limits: `m` and `n` are at most 60, weights and budgets are integers from 0 to 10**9, `start` and `finish` are valid cell coordinates, and the budgets of `start` and `finish` are at least 1. A correct solution must handle the largest allowed inputs in about a second.

Worked example:
weights = [[2, 5], [3, 4]]
budgets = [[1, 1], [1, 1]]
start = (0, 0)
finish = (1, 1)

Valid paths have bottleneck costs 5 via (0, 1) and 4 via (1, 0). The returned value is 4.
'''

ENTRY = "grid_path_min_bottleneck_under_cell_budgets"


def brute(weights, budgets, start, finish):
    if not weights:
        return None
    m = len(weights)
    n = len(weights[0]) if m else 0
    if n == 0:
        return None
    start = tuple(start)
    finish = tuple(finish)
    if budgets[start[0]][start[1]] < 1 or budgets[finish[0]][finish[1]] < 1:
        return None

    usage = [[0 for _ in range(n)] for _ in range(m)]
    usage[start[0]][start[1]] = 1
    stack = [(start, usage, weights[start[0]][start[1]])]
    best = None
    moves = ((1, 0), (-1, 0), (0, 1), (0, -1))

    while stack:
        cell, usage, cur_max = stack.pop()
        if cell == finish:
            if best is None or cur_max < best:
                best = cur_max
            continue
        r, c = cell
        for dr, dc in moves:
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n and usage[nr][nc] < budgets[nr][nc]:
                new_usage = [row[:] for row in usage]
                new_usage[nr][nc] += 1
                stack.append(((nr, nc), new_usage, max(cur_max, weights[nr][nc])))
    return best


def gen_small(rng):
    cases = [
        ([[7]], [[1]], (0, 0), (0, 0)),
        ([[3, 9]], [[1, 1]], (0, 0), (0, 1)),
        ([[3], [9]], [[1], [1]], (0, 0), (1, 0)),
        ([[1, 2], [3, 4]], [[1, 1], [1, 1]], (0, 0), (1, 1)),
        ([[5, 5], [5, 5]], [[1, 1], [1, 1]], (0, 0), (1, 1)),
        ([[0, 0], [0, 0]], [[1, 1], [1, 1]], (0, 0), (1, 1)),
        ([[10 ** 9, 0], [0, 10 ** 9]], [[1, 1], [1, 1]], (0, 0), (1, 1)),
        ([[0, 10 ** 9], [10 ** 9, 0]], [[1, 1], [1, 1]], (0, 0), (1, 1)),
        ([[1, 2], [2, 3]], [[1, 1], [1, 1]], (0, 0), (1, 1)),
        ([[1, 2], [2, 3]], [[1, 0], [0, 1]], (0, 0), (1, 1)),
        ([[1, 2], [2, 3]], [[1, 1], [0, 1]], (0, 0), (1, 1)),
        ([[1, 2], [2, 3]], [[1, 0], [1, 1]], (0, 0), (1, 1)),
        ([[1, 2, 3], [4, 5, 6]], [[1, 1, 1], [1, 1, 1]], (0, 0), (1, 2)),
        ([[2, 1], [1, 2]], [[1, 1], [1, 1]], (0, 0), (1, 1)),
        ([[2, 1], [1, 2]], [[1, 1], [1, 1]], (0, 0), (1, 0)),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[1, 1, 1], [1, 1, 1], [1, 1, 1]], (0, 0), (2, 2)),
        ([[1, 2], [3, 4]], [[2, 1], [1, 2]], (0, 0), (1, 1)),
        ([[1, 2], [3, 4]], [[1, 2], [2, 1]], (0, 0), (1, 1)),
        ([[1, 2, 3], [4, 5, 6]], [[1, 2, 1], [1, 1, 1]], (0, 0), (1, 2)),
        ([[0, 0, 0], [0, 0, 0], [0, 0, 0]], [[2, 2, 2], [2, 2, 2], [2, 2, 2]], (0, 0), (2, 2)),
        ([[9, 9, 9], [9, 9, 9], [9, 9, 9]], [[1, 1, 1], [1, 1, 1], [1, 1, 1]], (0, 0), (2, 2)),
        ([[1, 2, 3, 4], [5, 6, 7, 8]], [[1, 1, 1, 1], [1, 1, 1, 1]], (0, 0), (1, 3)),
        ([[1, 2], [3, 4], [5, 6]], [[1, 1], [1, 1], [1, 1]], (0, 0), (2, 1)),
        ([[1, 2, 3], [4, 5, 6]], [[1, 1, 1], [1, 1, 0]], (0, 0), (1, 2)),
        ([[1, 2, 3], [4, 5, 6]], [[0, 1, 1], [1, 1, 1]], (0, 0), (1, 2)),
    ]
    for _ in range(20):
        m = rng.randint(1, 2)
        n = rng.randint(1, 2)
        weights = [[rng.randint(0, 9) for _ in range(n)] for _ in range(m)]
        budgets = [[rng.randint(1, 2) for _ in range(n)] for _ in range(m)]
        start = (0, 0)
        finish = (m - 1, n - 1)
        budgets[start[0]][start[1]] = max(1, budgets[start[0]][start[1]])
        budgets[finish[0]][finish[1]] = max(1, budgets[finish[0]][finish[1]])
        cases.append((weights, budgets, start, finish))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        m = 50
        n = 50
        weights = [[rng.randint(0, 10 ** 9) for _ in range(n)] for _ in range(m)]
        budgets = [[1000 for _ in range(n)] for _ in range(m)]
        start = (0, 0)
        finish = (m - 1, n - 1)
        cases.append((weights, budgets, start, finish))
    return cases
