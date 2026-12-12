import random

SPEC = '''
tree_path_xor_cover_cost(n, edges, root, edge_xor, vertex_cost, edge_cost, forbidden)

Given a tree on vertices 0..n-1, find the minimum cost of a vertex/edge cover that makes every forbidden path-xor label impossible.

Input:
- n: number of vertices.
- edges: list of [u, v], undirected, forming a tree. len(edges) == n - 1.
- root: root vertex label.
- edge_xor: list of nonnegative integers, same length as edges; xor label of edge i.
- vertex_cost: list of n nonnegative integers; cost to select vertex v.
- edge_cost: list of len(edges) nonnegative integers; cost to select edge i.
- forbidden: list of nonnegative integers.

Definitions:
- p(v) is the xor of edge_xor over the unique path from root to v. p(root) = 0.
- v is bad if p(v) is in set(forbidden).
- A cover is a subset of vertices and a subset of edges. A bad node v is covered if v is selected, or at least one edge on the path from root to v is selected.
- The cost of a cover is sum(vertex_cost[v] for selected v) + sum(edge_cost[i] for selected edge i).
- Return the minimum cost of a valid cover.

Rules:
- All values are plain Python literals.
- 1 <= n <= 5000, 0 <= len(forbidden) <= 20.
- edge_xor and forbidden values are nonnegative integers less than 2^20.
- vertex_cost and edge_cost are nonnegative integers up to 10^9.
- The solution must handle n = 5000 in about one second.

Worked example:
tree_path_xor_cover_cost(3, [[0, 1], [1, 2]], 0, [5, 3], [10, 20, 30], [100, 100], [6])
returns 30, because p(0)=0, p(1)=5, p(2)=5 xor 3 = 6, so only vertex 2 is bad; selecting vertex 2 costs 30.
'''

ENTRY = "tree_path_xor_cover_cost"


def brute(n, edges, root, edge_xor, vertex_cost, edge_cost, forbidden):
    adj = [[] for _ in range(n)]
    for i, (u, v) in enumerate(edges):
        adj[u].append((v, i))
        adj[v].append((u, i))

    p = [0] * n
    parent = [-1] * n
    parent_edge = [-1] * n
    stack = [(root, -1, -1, 0)]
    while stack:
        v, par, pe, x = stack.pop()
        p[v] = x
        parent[v] = par
        parent_edge[v] = pe
        for to, ei in adj[v]:
            if ei == pe:
                continue
            stack.append((to, v, ei, x ^ edge_xor[ei]))

    path_edges = [[] for _ in range(n)]
    for v in range(n):
        if parent[v] == -1:
            path_edges[v] = []
        else:
            path_edges[v] = path_edges[parent[v]] + [parent_edge[v]]

    bad = [p[v] in set(forbidden) for v in range(n)]
    m = len(edges)
    best = None

    for vs in range(1 << n):
        vertex_part = 0
        for v in range(n):
            if (vs >> v) & 1:
                vertex_part += vertex_cost[v]
        for es in range(1 << m):
            ok = True
            for v in range(n):
                if not bad[v]:
                    continue
                if (vs >> v) & 1:
                    continue
                covered = False
                for ei in path_edges[v]:
                    if (es >> ei) & 1:
                        covered = True
                        break
                if not covered:
                    ok = False
                    break
            if not ok:
                continue
            edge_part = 0
            for i in range(m):
                if (es >> i) & 1:
                    edge_part += edge_cost[i]
            cost = vertex_part + edge_part
            if best is None or cost < best:
                best = cost
    return best


def gen_small(rng):
    cases = [
        (1, [], 0, [], [5], [], []),
        (1, [], 0, [], [7], [], [0]),
        (2, [[0, 1]], 0, [0], [3, 4], [10], [0]),
        (2, [[0, 1]], 0, [7], [5, 6], [1], [7]),
        (3, [[0, 1], [1, 2]], 0, [1, 1], [100, 100, 2], [100, 100], [0]),
        (2, [[0, 1]], 0, [9], [5, 5], [5], [9]),
        (2, [[0, 1]], 0, [(1 << 20) - 1], [10 ** 9, 10 ** 9], [10 ** 9], [(1 << 20) - 1]),
        (4, [[0, 1], [0, 2], [0, 3]], 0, [1, 2, 3], [0, 0, 0, 4], [100, 100, 100], [3]),
        (3, [[0, 1], [1, 2]], 0, [5, 3], [10, 20, 30], [100, 100], [6]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], 0, [2, 4, 8, 16], [1, 2, 3, 4, 5], [7, 8, 9, 10], [0]),
    ]
    for _ in range(20):
        n = rng.randint(1, 6)
        edges = []
        for i in range(1, n):
            par = rng.randint(0, i - 1)
            edges.append([par, i])
        edge_xor = [rng.randint(0, 15) for _ in edges]
        vertex_cost = [rng.randint(0, 20) for _ in range(n)]
        edge_cost = [rng.randint(0, 20) for _ in edges]
        forbidden = [rng.randint(0, 15) for _ in range(rng.randint(0, 3))]
        cases.append((n, edges, 0, edge_xor, vertex_cost, edge_cost, forbidden))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 5000
        edges = []
        for i in range(1, n):
            par = rng.randint(0, i - 1)
            edges.append([par, i])
        edge_xor = [rng.randint(0, (1 << 20) - 1) for _ in edges]
        vertex_cost = [rng.randint(1, 1000) for _ in range(n)]
        edge_cost = [rng.randint(1, 1000) for _ in edges]
        forbidden = [rng.randint(0, (1 << 20) - 1) for _ in range(5)]
        cases.append((n, edges, 0, edge_xor, vertex_cost, edge_cost, forbidden))
    return cases
