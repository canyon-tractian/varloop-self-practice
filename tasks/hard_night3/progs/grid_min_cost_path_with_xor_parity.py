import random

SPEC = '''
grid_min_cost_path_with_xor_parity(weights, start, end, required_parity)

You are given an R by C grid of nonnegative integer vertex weights. Moves are only
from a cell to the cell directly to its right or directly below it. `start` and
`end` are `(row, col)` tuples with `start_row <= end_row` and `start_col <= end_col`.

The cost of a path is the sum of the weights of all cells visited after the start
cell, i.e. the destination cell of every traversed edge. The parity of an edge is
the parity of the weight of the cell it leads into. The parity of a path is the
XOR of the parities of all traversed edges.

Return the minimum cost of a path from `start` to `end` whose path parity equals
`required_parity`. If no such path exists, return -1. If `start == end`, the path
has cost 0 and parity 0.

Input limits: 1 <= R, C <= 200; 0 <= weights[i][j] <= 10**9; required_parity is
0 or 1. A solution must handle the largest inputs in about one second.

Worked example:
weights = [[2, 3], [4, 5]]
start = (0, 0)
end = (1, 1)
required_parity = 1
Return 9.
'''

ENTRY = "grid_min_cost_path_with_xor_parity"

def brute(weights, start, end, required_parity):
    R = len(weights)
    C = len(weights[0]) if R else 0
    sr, sc = start
    er, ec = end
    best = None

    def rec(r, c, cost, parity):
        nonlocal best
        if (r, c) == (er, ec):
            if parity == required_parity:
                if best is None or cost < best:
                    best = cost
            return
        for dr, dc in ((0, 1), (1, 0)):
            nr, nc = r + dr, c + dc
            if nr >= R or nc >= C:
                continue
            if nr > er or nc > ec:
                continue
            w = weights[nr][nc]
            rec(nr, nc, cost + w, parity ^ (w % 2))

    rec(sr, sc, 0, 0)
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        ([[0]], (0, 0), (0, 0), 0),
        ([[0]], (0, 0), (0, 0), 1),
        ([[5, 3]], (0, 0), (0, 1), 1),
        ([[5, 4]], (0, 0), (0, 1), 0),
        ([[5, 4]], (0, 0), (0, 1), 1),
        ([[7], [2]], (0, 0), (1, 0), 0),
        ([[7], [3]], (0, 0), (1, 0), 1),
        ([[1, 1], [1, 1]], (0, 0), (1, 1), 0),
        ([[1, 1], [1, 1]], (0, 0), (1, 1), 1),
        ([[2, 3], [4, 5]], (0, 0), (1, 1), 1),
        ([[2, 3], [4, 5]], (0, 0), (1, 1), 0),
        ([[0, 0], [0, 0]], (0, 0), (1, 1), 0),
        ([[10**9, 10**9], [10**9, 10**9]], (0, 0), (1, 1), 0),
        ([[10**9 + 1, 10**9 + 1], [10**9 + 1, 10**9 + 1]], (0, 0), (1, 1), 1),
        ([[1, 2], [3, 4]], (0, 0), (1, 1), 0),
        ([[1, 2], [3, 4]], (0, 0), (1, 1), 1),
        ([[5, 6], [7, 8]], (0, 0), (1, 1), 0),
        ([[5, 6], [7, 8]], (0, 0), (1, 1), 1),
        ([[1, 1, 1]], (0, 0), (0, 2), 0),
        ([[1, 1, 1]], (0, 0), (0, 2), 1),
        ([[2, 3, 4]], (0, 0), (0, 2), 1),
        ([[2, 3, 4]], (0, 0), (0, 2), 0),
        ([[3, 4, 5]], (0, 0), (0, 2), 1),
        ([[3, 4, 5]], (0, 0), (0, 2), 0),
        ([[1, 2, 3], [4, 5, 6]], (0, 0), (1, 2), 0),
        ([[1, 2, 3], [4, 5, 6]], (0, 0), (1, 2), 1),
    ]
    while len(cases) < 30:
        R = rng.randint(1, 3)
        C = rng.randint(1, 3)
        weights = [[rng.randint(0, 5) for _ in range(C)] for _ in range(R)]
        cases.append((weights, (0, 0), (R - 1, C - 1), rng.randint(0, 1)))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        R = 200
        C = 200
        weights = [[rng.randint(0, 10**9) for _ in range(C)] for _ in range(R)]
        cases.append((weights, (0, 0), (R - 1, C - 1), rng.randint(0, 1)))
    return cases
