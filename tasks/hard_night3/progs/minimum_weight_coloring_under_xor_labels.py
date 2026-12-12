import itertools

SPEC = '''
minimum_weight_coloring_under_xor_labels(n, edges, color_count, vertex_cost, edge_forbidden)

Color the vertices of an undirected graph with colors 0 and 1. Colors are XORed bitwise: color 0 xor color 0 = 0, color 0 xor color 1 = 1, color 1 xor color 0 = 1, and color 1 xor color 1 = 0.

Input:
- n: number of vertices, 0 <= n <= 100000. Vertices are numbered 0..n-1.
- edges: list of [u, v], undirected edges. The graph may be disconnected, may contain duplicate edges, and may contain self-loops. len(edges) <= 200000.
- color_count: always 2.
- vertex_cost: list of length n; vertex_cost[i] = [cost_of_color_0, cost_of_color_1], with integer costs from 0 to 10^9.
- edge_forbidden: list of length len(edges); edge_forbidden[i] is a list of integers from {0, 1}. For edge i = edges[i], if (color(u) xor color(v)) is in edge_forbidden[i], the coloring is invalid.

Return the minimum possible sum of vertex_cost[i][color(i)] over all valid colorings, or -1 if no valid coloring exists.

The solution must handle the largest sizes above in about one second.

Worked example:
minimum_weight_coloring_under_xor_labels(
    3,
    [[0, 1], [1, 2]],
    2,
    [[5, 1], [3, 4], [2, 6]],
    [[1], [0]]
)
returns 7.
Reason: edge 0 forbids XOR 1, so colors 0 and 1 are equal. Edge 1 forbids XOR 0, so colors 1 and 2 are different. Choosing color 1 for vertices 0 and 1 and color 0 for vertex 2 costs 1 + 4 + 2 = 7.
'''

ENTRY = "minimum_weight_coloring_under_xor_labels"

def brute(n, edges, color_count, vertex_cost, edge_forbidden):
    best = None
    for bits in itertools.product([0, 1], repeat=n):
        valid = True
        for (u, v), forbidden in zip(edges, edge_forbidden):
            if (bits[u] ^ bits[v]) in forbidden:
                valid = False
                break
        if not valid:
            continue
        total = sum(vertex_cost[i][bits[i]] for i in range(n))
        if best is None or total < best:
            best = total
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        (0, [], 2, [], []),
        (1, [], 2, [[9, 4]], []),
        (2, [[0, 1]], 2, [[5, 5], [5, 5]], [[0, 1]]),
        (2, [[0, 1]], 2, [[1, 2], [3, 4]], [[0]]),
        (2, [[0, 1]], 2, [[1, 2], [3, 4]], [[1]]),
        (2, [[0, 1]], 2, [[1, 2], [3, 4]], [[]]),
        (3, [[0, 0]], 2, [[8, 2], [0, 0], [0, 0]], [[0]]),
        (3, [[0, 0]], 2, [[8, 2], [0, 0], [0, 0]], [[1]]),
        (3, [[0, 1], [1, 2], [2, 0]], 2, [[0, 0], [0, 0], [0, 0]], [[0], [0], [0]]),
        (4, [[0, 1], [1, 2], [2, 3], [3, 0]], 2, [[0, 0], [0, 0], [0, 0], [0, 0]], [[0], [0], [0], [0]]),
        (4, [[0, 1], [1, 2], [2, 3], [3, 0]], 2, [[0, 0], [0, 0], [0, 0], [0, 0]], [[0], [0], [0], [1]]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0]], 2, [[0, 0], [0, 0], [0, 0], [0, 0], [0, 0]], [[0], [0], [0], [0], [0]]),
    ]
    for _ in range(35):
        n = rng.randint(0, 4)
        m = rng.randint(0, 4) if n > 0 else 0
        edges = []
        for _ in range(m):
            u = rng.randint(0, n - 1)
            v = rng.randint(0, n - 1)
            edges.append([u, v])
        vertex_cost = [[rng.randint(0, 20), rng.randint(0, 20)] for _ in range(n)]
        edge_forbidden = [rng.choice([[], [0], [1], [0, 1]]) for _ in edges]
        cases.append((n, edges, 2, vertex_cost, edge_forbidden))
    return cases

def gen_large(rng):
    n = 100000

    edges1 = []
    for _ in range(150000):
        edges1.append([rng.randrange(n), rng.randrange(n)])
    vertex_cost1 = [[rng.randint(0, 1000), rng.randint(0, 1000)] for _ in range(n)]
    edge_forbidden1 = [rng.choice([[], [0], [1], [0, 1]]) for _ in edges1]
    case1 = (n, edges1, 2, vertex_cost1, edge_forbidden1)

    edges2 = [[0, 1], [1, 2], [2, 0]]
    for _ in range(149997):
        edges2.append([rng.randrange(n), rng.randrange(n)])
    vertex_cost2 = [[rng.randint(0, 1000), rng.randint(0, 1000)] for _ in range(n)]
    edge_forbidden2 = [[0], [0], [0]]
    for _ in range(149997):
        edge_forbidden2.append(rng.choice([[], [0], [1], [0, 1]]))
    case2 = (n, edges2, 2, vertex_cost2, edge_forbidden2)

    edges3 = [[i, i + 1] for i in range(n - 1)]
    for _ in range(50000):
        edges3.append([rng.randrange(n), rng.randrange(n)])
    vertex_cost3 = [[rng.randint(0, 1000), rng.randint(0, 1000)] for _ in range(n)]
    edge_forbidden3 = [[0] for _ in range(n - 1)]
    for _ in range(50000):
        edge_forbidden3.append([])
    case3 = (n, edges3, 2, vertex_cost3, edge_forbidden3)

    return [case1, case2, case3]
