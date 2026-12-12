import itertools

SPEC = '''
grid_path_max_cut_under_xor_labels(rows, cols, labels, target)

Given a binary grid graph with rows x cols vertices, adjacent vertices are connected by unweighted edges. Each vertex has an xor label labels[i][j] in {0, 1}. Choose a cut bit b[i][j] in {0, 1} for every vertex.

Cut weight is the number of grid edges whose two endpoint cut bits differ. The xor constraint is: xor of labels[i][j] over all vertices with b[i][j] = 1 equals target.

Return the maximum possible cut weight as an integer. If no assignment satisfies the xor constraint, return -1.

Input limits: 0 <= rows, cols <= 7; labels is a rows by cols list of 0/1 integers; target is 0 or 1. The largest inputs are 7 x 7 grids. A correct solution must handle three 7 x 7 inputs in about one second.

Worked example:
grid_path_max_cut_under_xor_labels(2, 2, [[0, 0], [0, 0]], 0)
returns 4, achieved by the checkerboard cut bits [[0, 1], [1, 0]], which cuts all four edges.
'''

ENTRY = "grid_path_max_cut_under_xor_labels"

def brute(rows, cols, labels, target):
    n = rows * cols
    best = -1
    for bits in itertools.product([0, 1], repeat=n):
        x = 0
        for i in range(rows):
            for j in range(cols):
                if bits[i * cols + j]:
                    x ^= labels[i][j]
        if x != target:
            continue
        cut = 0
        for i in range(rows):
            for j in range(cols):
                b = bits[i * cols + j]
                if j + 1 < cols and bits[i * cols + j + 1] != b:
                    cut += 1
                if i + 1 < rows and bits[(i + 1) * cols + j] != b:
                    cut += 1
        if cut > best:
            best = cut
    return best

def gen_small(rng):
    cases = [
        (0, 0, [], 0),
        (0, 0, [], 1),
        (1, 1, [[0]], 0),
        (1, 1, [[0]], 1),
        (1, 1, [[1]], 0),
        (1, 1, [[1]], 1),
        (1, 2, [[0, 0]], 0),
        (1, 2, [[0, 1]], 1),
        (1, 2, [[1, 1]], 0),
        (1, 2, [[1, 1]], 1),
        (2, 1, [[0], [0]], 0),
        (2, 1, [[1], [1]], 0),
        (2, 2, [[0, 0], [0, 0]], 0),
        (2, 2, [[1, 1], [1, 1]], 0),
        (2, 2, [[1, 1], [1, 1]], 1),
        (2, 3, [[0, 1, 0], [1, 0, 1]], 0),
        (3, 2, [[1, 0], [0, 1], [1, 1]], 1),
        (3, 3, [[0, 1, 0], [1, 1, 0], [0, 0, 1]], 0),
    ]
    for _ in range(12):
        rows = rng.randint(1, 3)
        cols = rng.randint(1, 3)
        labels = [[rng.randint(0, 1) for _ in range(cols)] for _ in range(rows)]
        target = rng.randint(0, 1)
        cases.append((rows, cols, labels, target))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        rows = 7
        cols = 7
        labels = [[rng.randint(0, 1) for _ in range(cols)] for _ in range(rows)]
        target = rng.randint(0, 1)
        cases.append((rows, cols, labels, target))
    return cases
