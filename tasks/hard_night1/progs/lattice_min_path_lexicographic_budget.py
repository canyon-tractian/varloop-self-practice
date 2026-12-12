import itertools

SPEC = '''
lattice_min_path_lexicographic_budget(R, C, h, v, bound)

Grid graph from (0, 0) to (R - 1, C - 1). Nodes are (i, j) with 0 <= i < R and 0 <= j < C.
Directed edges go only right or down:
- right edge (i, j) -> (i, j + 1), for 0 <= j < C - 1, with label h[i][j];
- down edge (i, j) -> (i + 1, j), for 0 <= i < R - 1, with label v[i][j].

A path uses exactly R - 1 down moves and C - 1 right moves. Its label sequence is the list of edge labels in traversal order, with length R + C - 2.

`bound` is a list of exactly R + C - 2 integers. A path is within budget iff its label sequence is lexicographically <= `bound` (compare element by element; equal lengths).

Return the number of within-budget paths whose label sequence is lexicographically minimal among all within-budget paths. If no within-budget path exists, return 0. The answer can be enormous, so return a Python integer.

Input limits: 1 <= R, C <= 160. All edge labels and all `bound` entries are integers in [-1000000000, 1000000000]. The largest inputs have R = C = 160. A correct solution must handle all three largest inputs in about one second total.

Worked example:
lattice_min_path_lexicographic_budget(2, 2, [[1], [1]], [[1, 1]], [1, 1])
returns 2.
The two paths are right-then-down and down-then-right; both have label sequence [1, 1], both are within budget, and the minimal sequence is [1, 1], so the count is 2.
'''

ENTRY = "lattice_min_path_lexicographic_budget"

def brute(R, C, h, v, bound):
    moves = R + C - 2
    paths = []
    for down_positions in itertools.combinations(range(moves), R - 1):
        down_set = set(down_positions)
        i = 0
        j = 0
        seq = []
        for k in range(moves):
            if k in down_set:
                seq.append(v[i][j])
                i += 1
            else:
                seq.append(h[i][j])
                j += 1
        paths.append(seq)
    valid = [seq for seq in paths if seq <= bound]
    if not valid:
        return 0
    minimal = min(valid)
    return sum(1 for seq in valid if seq == minimal)

def gen_small(rng):
    cases = [
        (1, 1, [[]], [], []),
        (1, 2, [[5]], [], [5]),
        (2, 1, [[], []], [[7]], [7]),
        (2, 2, [[1], [9]], [[1, 9]], [1, 1]),
        (2, 2, [[1], [1]], [[1, 1]], [1, 1]),
        (2, 2, [[1], [9]], [[1, 9]], [2, 0]),
        (2, 2, [[1], [9]], [[1, 9]], [1, 8]),
        (2, 2, [[1], [9]], [[1, 9]], [1, 9]),
        (2, 2, [[-5], [9]], [[-5, 9]], [-10, -10]),
        (2, 2, [[-5], [9]], [[-5, 9]], [-4, -4]),
        (3, 1, [[], [], []], [[3], [4]], [3, 4]),
        (1, 3, [[2, 3]], [], [2, 3]),
        (3, 2, [[1], [2], [3]], [[4, 5], [6, 7]], [1, 5, 7]),
        (3, 2, [[1], [2], [3]], [[4, 5], [6, 7]], [4, 6, 3]),
        (3, 2, [[1], [2], [3]], [[4, 5], [6, 7]], [1, 9, 9]),
        (3, 2, [[1], [2], [3]], [[4, 5], [6, 7]], [1, 5, 9]),
        (3, 3, [[1, 2], [3, 4], [5, 6]], [[7, 8, 9], [10, 11, 12]], [1, 2, 7, 10]),
        (4, 2, [[1], [2], [3], [4]], [[5, 6], [7, 8], [9, 10]], [1, 5, 7, 9]),
        (2, 4, [[1, 2, 3], [4, 5, 6]], [[7, 8, 9, 10]], [1, 2, 3, 7]),
        (4, 4, [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]], [[13, 14, 15, 16], [17, 18, 19, 20], [21, 22, 23, 24]], [1, 2, 3, 13, 17, 21]),
    ]
    for _ in range(10):
        r = rng.randint(1, 3)
        c = rng.randint(1, 3)
        h = [[rng.randint(-2, 2) for _ in range(c - 1)] for _ in range(r)]
        v = [[rng.randint(-2, 2) for _ in range(c)] for _ in range(r - 1)]
        bound = [rng.randint(-3, 3) for _ in range(r + c - 2)]
        cases.append((r, c, h, v, bound))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        r = 160
        c = 160
        h = [[rng.randint(-1000000000, 1000000000) for _ in range(c - 1)] for _ in range(r)]
        v = [[rng.randint(-1000000000, 1000000000) for _ in range(c)] for _ in range(r - 1)]
        bound = [rng.randint(-1000000000, 1000000000) for _ in range(r + c - 2)]
        cases.append((r, c, h, v, bound))
    return cases
