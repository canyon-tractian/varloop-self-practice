SPEC = '''general_graph_weighted_blossom_vertex_cover(n, edges, vertex_weights)

Compute, for a simple undirected graph on vertices 0..n-1, the maximum matching size and the minimum vertex cover weight.

Input rules:
- n is a nonnegative integer.
- edges is a list of [u, v] pairs with 0 <= u < v < n. There are no loops and no duplicate edges.
- vertex_weights is a list of n nonnegative integers.
- The graph is guaranteed to be bipartite, but the bipartition is not given.
- A matching is a set of edges with no shared endpoint. A vertex cover is a set of vertices such that every edge has at least one endpoint in the set.

Return exactly a tuple (maximum_matching_size, minimum_vertex_cover_weight):
- maximum_matching_size is the maximum number of edges in a matching.
- minimum_vertex_cover_weight is the minimum sum of vertex_weights over all vertex covers.

Input size limits:
- 0 <= n <= 500.
- 0 <= len(edges) <= 4000.
- 0 <= vertex_weights[i] <= 10^9.
- The solution must handle the largest sizes in about one second.

Worked example:
general_graph_weighted_blossom_vertex_cover(4, [[0, 2], [0, 3], [1, 2], [1, 3]], [1, 2, 3, 4])
returns (2, 3).
Reason: edges 0-2 and 1-3 form a matching of size 2. The vertex set {0, 1} covers every edge and has weight 1 + 2 = 3, which is minimal.
'''

ENTRY = "general_graph_weighted_blossom_vertex_cover"

def brute(n, edges, vertex_weights):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)

    match = [-1] * n

    def try_augment(v, seen):
        for to in adj[v]:
            if seen[to]:
                continue
            seen[to] = True
            if match[to] == -1 or try_augment(match[to], seen):
                match[v] = to
                match[to] = v
                return True
        return False

    matching_size = 0
    for v in range(n):
        seen = [False] * n
        if try_augment(v, seen):
            matching_size += 1

    best_cover = 0
    for mask in range(1, 1 << n):
        cover = [((mask >> i) & 1) == 1 for i in range(n)]
        if all(cover[u] or cover[v] for u, v in edges):
            weight = sum(vertex_weights[i] for i in range(n) if cover[i])
            if weight < best_cover:
                best_cover = weight

    return (matching_size, best_cover)

def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [], [10]),
        (2, [[0, 1]], [3, 4]),
        (2, [], [0, 0]),
        (3, [[0, 1], [0, 2]], [1, 1, 1]),
        (4, [[0, 2], [0, 3], [1, 2], [1, 3]], [1, 2, 3, 4]),
        (4, [[0, 2], [1, 3]], [5, 5, 5, 5]),
        (4, [], [0, 0, 0, 0]),
        (5, [[0, 2], [0, 3], [1, 3], [1, 4]], [2, 2, 2, 2, 2]),
        (5, [[0, 2], [0, 3], [0, 4], [1, 2], [1, 3], [1, 4]], [1, 1, 100, 100, 100]),
        (6, [[0, 3], [0, 4], [1, 3], [1, 5], [2, 4], [2, 5]], [1, 2, 3, 4, 5, 6]),
        (6, [], [7, 7, 7, 7, 7, 7]),
        (6, [[0, 3], [1, 4], [2, 5]], [0, 0, 0, 0, 0, 0]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        k = n // 2
        edges = []
        for u in range(k):
            for v in range(k, n):
                if rng.random() < 0.35:
                    edges.append([u, v])
        weights = [rng.choice([0, 1, 2, 3, 5]) for _ in range(n)]
        cases.append((n, edges, weights))
    return cases[:30]

def gen_large(rng):
    cases = []
    for n, density in [(250, 0.05), (350, 0.04), (500, 0.05)]:
        k = n // 2
        edges = []
        for u in range(k):
            for v in range(k, n):
                if rng.random() < density:
                    edges.append([u, v])
        weights = [rng.randint(0, 10 ** 9) for _ in range(n)]
        cases.append((n, edges, weights))
    return cases
