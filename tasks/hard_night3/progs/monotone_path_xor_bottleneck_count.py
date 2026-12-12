SPEC = '''
monotone_path_xor_bottleneck_count(h_edges, v_edges, target, threshold)

Count monotone grid paths from cell (0, 0) to cell (rows - 1, cols - 1) using only right and down moves.

Inputs:
- h_edges: list of rows lists, each of length cols - 1. h_edges[i][j] is the weight of the horizontal edge from (i, j) to (i, j + 1).
- v_edges: list of rows - 1 lists, each of length cols. v_edges[i][j] is the weight of the vertical edge from (i, j) to (i + 1, j).
- target: nonnegative integer.
- threshold: nonnegative integer.

For a path, compute:
- xor_sum = xor of the weights of all traversed edges.
- max_edge = maximum weight of traversed edges. For the empty path on a single cell, max_edge is 0.

Return the number of monotone paths such that xor_sum == target and max_edge < threshold. The count may be very large; return a Python integer.

Rules:
- rows and cols are at least 0.
- If rows == 0 or cols == 0, return 0.
- If rows == 1 and cols == 1, return 1 when target == 0 and 0 < threshold, otherwise 0.
- Edge weights and target are integers from 0 to 15.
- threshold is an integer from 0 to 16.
- rows and cols are at most 700.
- The solution must handle the largest sizes in about one second.

Worked example:
monotone_path_xor_bottleneck_count([[1], [2]], [[3, 4]], 1, 4) == 1

Explanation: the two paths are right-then-down with xor 1 ^ 4 = 5 and max edge 4, or down-then-right with xor 3 ^ 2 = 1 and max edge 3. Only the second path has xor 1 and max edge below 4.
'''

ENTRY = "monotone_path_xor_bottleneck_count"


def brute(h_edges, v_edges, target, threshold):
    rows = len(h_edges)
    if rows == 0:
        return 0
    cols = len(h_edges[0]) + 1
    if cols == 0:
        return 0
    if rows == 1 and cols == 1:
        return 1 if target == 0 and 0 < threshold else 0

    count = 0
    stack = [(0, 0, 0, 0)]
    while stack:
        i, j, xor_sum, max_edge = stack.pop()
        if i == rows - 1 and j == cols - 1:
            if xor_sum == target and max_edge < threshold:
                count += 1
            continue

        if j < cols - 1:
            w = h_edges[i][j]
            if w < threshold:
                stack.append((i, j + 1, xor_sum ^ w, max(max_edge, w)))

        if i < rows - 1:
            w = v_edges[i][j]
            if w < threshold:
                stack.append((i + 1, j, xor_sum ^ w, max(max_edge, w)))

    return count


def gen_small(rng):
    return [
        ([], [], 0, 1),
        ([[]], [], 0, 1),
        ([[]], [], 1, 1),
        ([[]], [], 0, 0),
        ([[]], [], 0, 16),
        ([[0]], [], 0, 1),
        ([[1]], [], 1, 1),
        ([[1]], [], 1, 2),
        ([[], []], [[0]], 0, 1),
        ([[], []], [[1]], 1, 2),
        ([[1], [2]], [[3, 4]], 1, 4),
        ([[1], [2]], [[3, 4]], 5, 5),
        ([[1], [2]], [[3, 4]], 5, 4),
        ([[0], [0]], [[0, 0]], 0, 1),
        ([[1], [1]], [[1, 1]], 0, 2),
        ([[1], [1]], [[1, 1]], 1, 2),
        ([[0, 1]], [], 1, 2),
        ([[0, 1]], [], 1, 1),
        ([[0, 1]], [], 0, 2),
        ([[], [], []], [[0], [0]], 0, 1),
        ([[], [], []], [[1], [1]], 0, 2),
        ([[], [], []], [[1], [1]], 1, 2),
        ([[1, 2], [3, 4]], [[5, 6, 7]], 0, 8),
        ([[0, 0], [0, 0]], [[0, 0, 0]], 0, 1),
        ([[1, 1], [1, 1]], [[1, 1, 1]], 1, 2),
        ([[0, 1], [1, 0]], [[0, 1, 0]], 1, 2),
        ([[2, 3], [4, 5]], [[6, 7, 8]], 15, 9),
        ([[15], [15]], [[15, 15]], 0, 16),
        ([[15], [15]], [[15, 15]], 0, 15),
        ([[7], [8]], [[9, 10]], 15, 11),
    ]


def gen_large(rng):
    rows = 700
    cols = 700
    cases = []
    for _ in range(3):
        h_edges = [[rng.randint(0, 15) for _ in range(cols - 1)] for _ in range(rows)]
        v_edges = [[rng.randint(0, 15) for _ in range(cols)] for _ in range(rows - 1)]
        target = rng.randint(0, 15)
        threshold = rng.choice([8, 16])
        cases.append((h_edges, v_edges, target, threshold))
    return cases
