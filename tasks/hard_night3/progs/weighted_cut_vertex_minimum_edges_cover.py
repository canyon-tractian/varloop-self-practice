SPEC = '''
weighted_cut_vertex_minimum_edges_cover(n, edges, node_weights, edge_costs, k)

You are given an undirected tree with n vertices labeled 0 through n-1. `edges` is a list of [u, v] pairs describing the n-1 undirected edges. `node_weights` is a list of n nonnegative integers. `edge_costs` is a list of n-1 nonnegative integers, where `edge_costs[i]` is the cost of cutting `edges[i]`.

Choose a set S of vertices to delete. Deleting a vertex removes it and all incident edges. An edge is cut if at least one endpoint is deleted. The cost of deleting vertex v is `node_weights[v]`; the cost of an edge is `edge_costs[i]` if at least one endpoint of `edges[i]` is deleted. The total cost is the sum of the node weights of deleted vertices plus the sum of the edge costs of cut edges.

After deletion, the remaining vertices induce a forest. The forest has connected components. You must choose S so that the remaining forest has exactly k connected components.

Return the minimum total cost as an integer. Return -1 if no such set S exists.

Input limits:
- 1 <= n <= 1200.
- edges is a valid tree on n vertices, so len(edges) == n - 1.
- 0 <= node_weights[i] <= 1000000000.
- 0 <= edge_costs[i] <= 1000000000.
- For n == 1, k == 1. For n >= 2, 1 <= k <= min(30, n - 1).
- The solution must handle the largest sizes in about one second.

Worked example:
n = 4
edges = [[0, 1], [1, 2], [1, 3]]
node_weights = [5, 1, 5, 5]
edge_costs = [10, 20, 30]
k = 3

Delete vertex 1. The remaining vertices 0, 2, and 3 are three separate components. The cost is node_weights[1] + edge_costs[0] + edge_costs[1] + edge_costs[2] = 1 + 10 + 20 + 30 = 61. Return 61.
'''

ENTRY = "weighted_cut_vertex_minimum_edges_cover"

def brute(n, edges, node_weights, edge_costs, k):
    def find(parent, x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(parent, a, b):
        ra = find(parent, a)
        rb = find(parent, b)
        if ra != rb:
            parent[rb] = ra

    best = None
    for mask in range(1 << n):
        deleted = [((mask >> i) & 1) == 1 for i in range(n)]
        parent = list(range(n))
        for u, v in edges:
            if not deleted[u] and not deleted[v]:
                union(parent, u, v)
        roots = {find(parent, i) for i in range(n) if not deleted[i]}
        if len(roots) != k:
            continue
        cost = sum(node_weights[i] for i in range(n) if deleted[i])
        for j, (u, v) in enumerate(edges):
            if deleted[u] or deleted[v]:
                cost += edge_costs[j]
        if best is None or cost < best:
            best = cost
    return best if best is not None else -1

def gen_small(rng):
    cases = [
        (1, [], [7], [], 1),
        (2, [[0, 1]], [3, 4], [9], 1),
        (2, [[0, 1]], [3, 4], [9], 2),
        (3, [[0, 1], [1, 2]], [1, 2, 3], [4, 5], 2),
        (4, [[0, 1], [1, 2], [1, 3]], [5, 1, 5, 5], [10, 20, 30], 3),
        (4, [[0, 1], [1, 2], [1, 3]], [0, 0, 0, 0], [0, 0, 0], 3),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [1, 2, 3, 4, 5], [1, 1, 1, 1], 2),
        (6, [[0, 1], [1, 2], [2, 3], [2, 4], [4, 5]], [2, 0, 4, 1, 3, 0], [5, 0, 2, 7, 1], 3),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 7)
        edges = []
        for i in range(1, n):
            p = rng.randint(0, i - 1)
            edges.append([p, i])
        node_weights = [rng.randint(0, 10) for _ in range(n)]
        edge_costs = [rng.randint(0, 10) for _ in range(n - 1)]
        if n == 1:
            k = 1
        else:
            k = rng.randint(1, min(3, n - 1))
            if rng.random() < 0.2:
                k = n + 1
        cases.append((n, edges, node_weights, edge_costs, k))
    return cases[:30]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1200
        edges = []
        for i in range(1, n):
            p = rng.randint(0, i - 1)
            edges.append([p, i])
        node_weights = [rng.randint(0, 1000) for _ in range(n)]
        edge_costs = [rng.randint(0, 1000) for _ in range(n - 1)]
        k = 30
        cases.append((n, edges, node_weights, edge_costs, k))
    return cases
