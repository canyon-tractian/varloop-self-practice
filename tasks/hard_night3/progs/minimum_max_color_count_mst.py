import itertools

SPEC = '''
minimum_max_color_count_mst(n, color_matrix)

You are given a complete graph K_n on vertices 0..n-1. Every edge (i, j), i < j, has a color given by color_matrix[i][j] (and color_matrix[j][i]). The diagonal of color_matrix is ignored.

Choose a spanning tree of K_n. For each color c, let count(c) be the number of tree edges whose color is c. The cost of the tree is max_c count(c), or 0 when the tree has no edges. Return the minimum possible cost over all spanning trees.

Input size limits: 0 <= n <= 12. Colors are nonempty strings. color_matrix is n x n, symmetric, and plain Python literals. The solution must handle the largest sizes in about one second.

Worked example:
minimum_max_color_count_mst(3, [['x', 'red', 'blue'], ['red', 'x', 'red'], ['blue', 'red', 'x']])
returns 1, because a spanning tree can use edges (0, 2) color blue and (1, 2) color red, giving counts blue=1 and red=1, so the maximum count is 1.
'''

ENTRY = "minimum_max_color_count_mst"


def brute(n, color_matrix):
    if n <= 1:
        return 0
    edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
    best = None
    for edge_indices in itertools.combinations(range(len(edges)), n - 1):
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        counts = {}
        ok = True
        for idx in edge_indices:
            i, j = edges[idx]
            if find(i) == find(j):
                ok = False
                break
            union(i, j)
            color = color_matrix[i][j]
            counts[color] = counts.get(color, 0) + 1
        if not ok:
            continue
        if len({find(i) for i in range(n)}) != 1:
            continue
        value = max(counts.values()) if counts else 0
        if best is None or value < best:
            best = value
    return best


def gen_small(rng):
    tuples = [
        (0, []),
        (1, [['x']]),
        (2, [['x', 'red'], ['red', 'x']]),
        (3, [['x', 'red', 'blue'], ['red', 'x', 'red'], ['blue', 'red', 'x']]),
        (3, [['x', 'red', 'red'], ['red', 'x', 'red'], ['red', 'red', 'x']]),
        (4, [['x', 'a', 'b', 'c'], ['a', 'x', 'a', 'b'], ['b', 'a', 'x', 'a'], ['c', 'b', 'a', 'x']]),
        (5, [['x', 'a', 'a', 'b', 'b'], ['a', 'x', 'b', 'a', 'b'], ['a', 'b', 'x', 'b', 'a'], ['b', 'a', 'b', 'x', 'a'], ['b', 'b', 'a', 'a', 'x']]),
        (6, [['x', 'a', 'b', 'c', 'd', 'e'], ['a', 'x', 'a', 'b', 'c', 'd'], ['b', 'a', 'x', 'a', 'b', 'c'], ['c', 'b', 'a', 'x', 'a', 'b'], ['d', 'c', 'b', 'a', 'x', 'a'], ['e', 'd', 'c', 'b', 'a', 'x']]),
    ]
    colors = ['red', 'blue', 'green']
    for _ in range(35):
        n = rng.choice([1, 2, 3, 4, 5, 6])
        cm = [['x' for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                color = rng.choice(colors)
                cm[i][j] = color
                cm[j][i] = color
        tuples.append((n, cm))
    return tuples


def gen_large(rng):
    def matrix(n, color):
        return [[color if i != j else 'x' for j in range(n)] for i in range(n)]

    return [
        (12, matrix(12, 'red')),
        (11, matrix(11, 'blue')),
        (12, matrix(12, 'green')),
    ]
