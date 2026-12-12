import random

SPEC = '''minimum_vertical_bottleneck_guarded_torus(rows, cols, weights, forbidden, source, sink) -> int

You are given a guarded torus grid of rows x cols. Each cell (r, c) has a nonnegative integer vertical bottleneck cost weights[r][c]. Cells listed in forbidden are guards and cannot be entered. From source, a path moves only one cell to the right or one cell down; it may not move up, left, diagonally, or wrap around. The vertical bottleneck cost of a path is the maximum weights[r][c] over all cells visited, including source and sink. Return the minimum vertical bottleneck cost over all valid monotone paths from source to sink. Return -1 if no valid path exists.

Input limits: 1 <= rows, cols <= 160; weights are integers from 0 to 10**9; forbidden contains distinct cells; source and sink are inside the grid and are not forbidden. The largest tests use rows = cols = 160 and must be solved in about one second.

Worked example: rows=2, cols=3, weights=[[1, 5, 9], [2, 3, 4]], forbidden=[[0, 1]], source=(0, 0), sink=(1, 2). The only valid path is (0, 0) -> (1, 0) -> (1, 1) -> (1, 2), with cell costs 1, 2, 3, 4, so the function returns 4.'''

ENTRY = "minimum_vertical_bottleneck_guarded_torus"


def brute(rows, cols, weights, forbidden, source, sink):
    forbidden_set = set(tuple(cell) for cell in forbidden)
    source = tuple(source)
    sink = tuple(sink)
    if source in forbidden_set or sink in forbidden_set:
        return -1

    best = None

    def rec(r, c, current_max):
        nonlocal best
        if (r, c) == sink:
            if best is None or current_max < best:
                best = current_max
            return
        for dr, dc in ((0, 1), (1, 0)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in forbidden_set:
                rec(nr, nc, max(current_max, weights[nr][nc]))

    rec(source[0], source[1], weights[source[0]][source[1]])
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        (1, 1, [[7]], [], (0, 0), (0, 0)),
        (1, 3, [[4, 5, 6]], [], (0, 0), (0, 2)),
        (3, 1, [[1], [2], [3]], [], (0, 0), (2, 0)),
        (2, 2, [[1, 9], [9, 2]], [], (0, 0), (1, 1)),
        (2, 2, [[1, 2], [3, 4]], [[0, 1], [1, 0]], (0, 0), (1, 1)),
        (2, 3, [[1, 5, 9], [2, 3, 4]], [[0, 1]], (0, 0), (1, 2)),
        (2, 2, [[0, 0], [0, 0]], [], (0, 0), (1, 1)),
        (2, 2, [[10 ** 9, 10 ** 9], [10 ** 9, 10 ** 9]], [], (0, 0), (1, 1)),
        (3, 3, [[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[1, 1]], (0, 0), (2, 2)),
        (2, 2, [[5, 1], [1, 5]], [], (0, 0), (1, 1)),
    ]
    while len(cases) < 25:
        r = rng.randint(1, 3)
        c = rng.randint(1, 3)
        weights = [[rng.randint(0, 9) for _ in range(c)] for _ in range(r)]
        forb = []
        for i in range(r):
            for j in range(c):
                if (i, j) in ((0, 0), (r - 1, c - 1)):
                    continue
                if rng.random() < 0.15:
                    forb.append([i, j])
        cases.append((r, c, weights, forb, (0, 0), (r - 1, c - 1)))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        r = c = 160
        weights = [[rng.randint(0, 1000) for _ in range(c)] for _ in range(r)]
        cases.append((r, c, weights, [], (0, 0), (r - 1, c - 1)))
    return cases
