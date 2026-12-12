import random

SPEC = '''
minimum_cut_under_fractional_knapsack_constraint(n, edges, vertex_weights, capacity)

You are given a tree with vertices 0 through n-1. edges is a list of [u, v, w] triples for undirected edges, where w is a nonnegative integer. vertex_weights has one positive integer per vertex. capacity is a nonnegative integer.

Choose a nonempty subset X of vertices to place on the source side. The remaining vertices are on the sink side. The source-side weight is the sum of vertex_weights[i] for i in X and must be at most capacity. The cut weight is the sum of w over edges with exactly one endpoint in X. Return the minimum possible cut weight. If no nonempty subset satisfies the weight constraint, return -1.

Input limits: 0 <= n <= 250; edges form a tree; 0 <= w <= 20; 1 <= vertex_weights[i] <= 5; 0 <= capacity <= 80. The largest cases must be solved in about one second.

Worked example: n=3, edges=[[0,1,5],[1,2,7]], vertex_weights=[2,3,4], capacity=3. Feasible nonempty source sets are {0} with weight 2 and cut 5, and {1} with weight 3 and cut 12. The minimum cut is 5, so return 5.
'''

ENTRY = "minimum_cut_under_fractional_knapsack_constraint"

def brute(n, edges, vertex_weights, capacity):
    best = None
    for mask in range(1, (1 << n)):
        weight = 0
        for i in range(n):
            if (mask >> i) & 1:
                weight += vertex_weights[i]
        if weight > capacity:
            continue
        cut = 0
        for u, v, w in edges:
            if (((mask >> u) & 1) != ((mask >> v) & 1)):
                cut += w
        if best is None or cut < best:
            best = cut
    if best is None:
        return -1
    return best

def gen_small(rng):
    cases = [
        (0, [], [], 0),
        (1, [], [1], 0),
        (1, [], [1], 1),
        (1, [], [5], 10),
        (2, [[0, 1, 3]], [1, 1], 0),
        (2, [[0, 1, 3]], [1, 1], 1),
        (2, [[0, 1, 3]], [1, 1], 2),
        (2, [[0, 1, 0]], [1, 1], 1),
        (2, [[0, 1, 7]], [5, 5], 4),
        (2, [[0, 1, 7]], [5, 5], 5),
        (3, [[0, 1, 5], [1, 2, 7]], [2, 3, 4], 3),
        (3, [[0, 1, 5], [1, 2, 7]], [2, 3, 4], 10),
        (3, [[0, 1, 5], [1, 2, 7]], [2, 3, 4], 2),
        (3, [[0, 1, 5], [1, 2, 7]], [2, 3, 4], 5),
        (3, [[0, 1, 4], [1, 2, 4]], [1, 1, 1], 1),
        (3, [[0, 1, 0], [1, 2, 0]], [1, 1, 1], 1),
        (4, [[0, 1, 1], [1, 2, 2], [2, 3, 3]], [1, 1, 1, 1], 2),
        (4, [[0, 1, 6], [1, 2, 6], [2, 3, 6]], [2, 2, 2, 2], 4),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 6)
        edges = []
        for i in range(1, n):
            parent = rng.randrange(i)
            edges.append([parent, i, rng.randint(0, 5)])
        vertex_weights = [rng.randint(1, 3) for _ in range(n)]
        capacity = rng.randint(0, sum(vertex_weights) + 1)
        cases.append((n, edges, vertex_weights, capacity))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 250
        edges = []
        for i in range(1, n):
            parent = rng.randrange(i)
            edges.append([parent, i, rng.randint(1, 20)])
        vertex_weights = [rng.randint(1, 5) for _ in range(n)]
        cases.append((n, edges, vertex_weights, 80))
    return cases
