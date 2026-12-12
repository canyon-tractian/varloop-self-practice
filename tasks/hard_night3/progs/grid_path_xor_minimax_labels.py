import random

SPEC = '''
grid_path_xor_minimax_labels(rows, cols, h, v, coord_budget, max_error)

Count monotone grid paths from (0, 0) to (rows - 1, cols - 1) using only right moves (i, j) -> (i, j + 1) and down moves (i, j) -> (i + 1, j).

Inputs:
- rows and cols are positive integers, at most 18.
- h is a rows by (cols - 1) list of nonnegative integers, where h[i][j] is the label of the horizontal edge from (i, j) to (i, j + 1).
- v is a (rows - 1) by cols list of nonnegative integers, where v[i][j] is the label of the vertical edge from (i, j) to (i + 1, j).
- All edge labels are 4-bit integers, i.e. between 0 and 15.
- coord_budget is a nonnegative integer. Every vertex (i, j) on a path, including the start and end, must satisfy i + j <= coord_budget.
- max_error is a nonnegative integer.

For a path, let l_1, ..., l_L be the edge labels in traversal order. Define the xor minimax error as:
- 0 if L <= 1;
- otherwise max_{1 <= k < L} (l_k xor l_{k + 1}).

Return the number of valid paths whose xor minimax error is at most max_error.

Limits: rows, cols <= 18; labels are 0..15; max_error is 0..15. The largest inputs are 18 by 18 grids. A correct solution must finish all three largest test cases in about a second.

Worked example:
grid_path_xor_minimax_labels(2, 2, [[1], [3]], [[5, 6]], 2, 7)
returns 2.
The two paths are:
- right then down: labels [1, 6], error 1 xor 6 = 7;
- down then right: labels [5, 3], error 5 xor 3 = 6.
Both errors are at most 7, so the answer is 2.
'''

ENTRY = "grid_path_xor_minimax_labels"


def brute(rows, cols, h, v, coord_budget, max_error):
    count = 0
    labels = []

    def rec(i, j):
        nonlocal count
        if i + j > coord_budget:
            return
        if i == rows - 1 and j == cols - 1:
            length = len(labels)
            if length <= 1:
                err = 0
            else:
                err = 0
                for k in range(length - 1):
                    err = max(err, labels[k] ^ labels[k + 1])
            if err <= max_error:
                count += 1
            return
        if j < cols - 1:
            labels.append(h[i][j])
            rec(i, j + 1)
            labels.pop()
        if i < rows - 1:
            labels.append(v[i][j])
            rec(i + 1, j)
            labels.pop()

    rec(0, 0)
    return count


def gen_small(rng):
    return [
        (1, 1, [], [], 0, 0),
        (1, 1, [], [], 0, 15),
        (1, 2, [[7]], [], 1, 0),
        (1, 2, [[7]], [], 1, 6),
        (2, 1, [], [[3]], 1, 2),
        (2, 2, [[1], [3]], [[5, 6]], 2, 0),
        (2, 2, [[1], [3]], [[5, 6]], 2, 4),
        (2, 2, [[1], [3]], [[5, 6]], 2, 5),
        (2, 3, [[1, 2], [3, 4]], [[5, 6, 7]], 3, 0),
        (3, 2, [[1], [2], [3]], [[4, 5], [6, 7]], 3, 0),
        (2, 2, [[0], [0]], [[0, 0]], 2, 0),
        (2, 2, [[15], [15]], [[15, 15]], 2, 0),
        (2, 2, [[15], [15]], [[0, 0]], 2, 15),
        (3, 3, [[0, 1], [2, 3], [4, 5]], [[6, 7, 8], [9, 10, 11]], 4, 15),
        (3, 3, [[0, 1], [2, 3], [4, 5]], [[6, 7, 8], [9, 10, 11]], 4, 0),
        (3, 3, [[0, 1], [2, 3], [4, 5]], [[6, 7, 8], [9, 10, 11]], 3, 15),
        (2, 2, [[5], [5]], [[5, 5]], 1, 0),
        (2, 2, [[5], [5]], [[5, 5]], 2, 5),
        (1, 3, [[1, 2]], [], 2, 3),
        (1, 3, [[1, 2]], [], 2, 2),
        (3, 1, [], [[1], [2]], 2, 3),
        (3, 1, [], [[1], [2]], 2, 2),
        (2, 2, [[7], [8]], [[9, 10]], 2, 15),
        (2, 2, [[7], [8]], [[9, 10]], 2, 0),
        (2, 2, [[1], [2]], [[3, 4]], 2, 7),
    ]


def gen_large(rng):
    cases = []
    for _ in range(3):
        rows = 18
        cols = 18
        h = [[rng.randint(0, 15) for _ in range(cols - 1)] for _ in range(rows)]
        v = [[rng.randint(0, 15) for _ in range(cols)] for _ in range(rows - 1)]
        cases.append((rows, cols, h, v, rows + cols - 2, rng.randint(0, 15)))
    return cases
