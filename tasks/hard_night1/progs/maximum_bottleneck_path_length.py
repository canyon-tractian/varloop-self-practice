SPEC = '''
maximum_bottleneck_path_length(n, edges, source, target)

You are given a directed weighted graph with n vertices numbered 0 through n - 1. edges is a list of (u, v, w) triples describing directed edges from u to v with integer weight w. The graph has no self-loops and no parallel edges: at most one edge exists between any ordered pair of vertices. source and target are distinct vertices. Weights are integers from 0 to 10^9 inclusive.

For any source-target path, define its bottleneck as the minimum edge weight on that path. Return the maximum bottleneck over all source-target paths. If no source-target path exists, return -1.

Input size limits: 2 <= n <= 2000, 0 <= len(edges) <= 20000, and 0 <= w <= 10^9. The solution must handle the largest inputs in about one second.

Worked example: maximum_bottleneck_path_length(3, [(0, 1, 9), (1, 2, 3), (0, 2, 7)], 0, 2) returns 7, because the path 0 -> 2 has bottleneck 7 while the path 0 -> 1 -> 2 has bottleneck 3.
'''

ENTRY = "maximum_bottleneck_path_length"

def brute(n, edges, source, target):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))

    best = -1
    visited = [False] * n

    def dfs(u, current_min):
        nonlocal best
        if u == target:
            if current_min > best:
                best = current_min
            return
        for v, w in adj[u]:
            if visited[v]:
                continue
            visited[v] = True
            if current_min is None:
                dfs(v, w)
            else:
                dfs(v, min(current_min, w))
            visited[v] = False

    visited[source] = True
    dfs(source, None)
    return best

def gen_small(rng):
    return [
        (2, [(0, 1, 5)], 0, 1),
        (2, [], 0, 1),
        (2, [(0, 1, 0)], 0, 1),
        (2, [(0, 1, 10 ** 9)], 0, 1),
        (3, [(0, 1, 1), (1, 2, 2)], 0, 2),
        (3, [(0, 1, 9), (1, 2, 3), (0, 2, 7)], 0, 2),
        (3, [(0, 1, 4), (0, 2, 4), (1, 2, 4)], 0, 2),
        (3, [(0, 1, 8), (1, 2, 2), (0, 2, 6)], 0, 2),
        (3, [(0, 1, 3), (1, 2, 3), (0, 2, 3)], 0, 2),
        (3, [(0, 1, 5), (1, 2, 5)], 0, 2),
        (3, [(0, 1, 2)], 0, 2),
        (4, [(0, 1, 2), (1, 2, 2), (2, 3, 2)], 0, 3),
        (4, [(0, 1, 9), (1, 2, 1), (2, 3, 9), (0, 3, 5)], 0, 3),
        (4, [(0, 1, 7), (1, 3, 7), (0, 2, 1), (2, 3, 9)], 0, 3),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 1)], 0, 3),
        (4, [(0, 1, 6), (1, 2, 6), (2, 3, 6), (0, 3, 6)], 0, 3),
        (4, [(0, 1, 10 ** 9), (1, 2, 0), (2, 3, 10 ** 9)], 0, 3),
        (4, [(0, 1, 5)], 0, 3),
        (5, [(0, 1, 1), (1, 2, 2), (2, 3, 3), (3, 4, 4)], 0, 4),
        (5, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 4, 4), (0, 4, 1)], 0, 4),
        (5, [(0, 1, 2), (0, 2, 2), (1, 3, 2), (2, 3, 2), (3, 4, 2)], 0, 4),
        (5, [(0, 1, 5), (1, 2, 5), (2, 3, 5), (3, 4, 5), (0, 4, 5)], 0, 4),
        (5, [(0, 1, 1), (1, 2, 9), (2, 3, 1), (3, 4, 9), (0, 4, 8)], 0, 4),
        (5, [(0, 1, 3), (1, 2, 3), (2, 3, 3), (3, 4, 3), (0, 2, 9), (2, 4, 9)], 0, 4),
        (5, [(0, 1, 2), (1, 2, 2), (2, 3, 2), (3, 4, 2), (0, 4, 2)], 0, 4),
        (5, [(0, 1, 2), (2, 3, 2)], 0, 4),
        (6, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1)], 0, 5),
        (6, [(0, 1, 9), (1, 2, 9), (2, 3, 9), (3, 4, 9), (4, 5, 9), (0, 5, 1)], 0, 5),
        (6, [(0, 1, 2), (1, 2, 2), (2, 3, 2), (3, 4, 2), (4, 5, 2), (0, 5, 2)], 0, 5),
        (6, [(0, 1, 1), (1, 2, 2), (2, 3, 3), (3, 4, 4), (4, 5, 5), (0, 5, 6)], 0, 5),
        (6, [(0, 1, 5), (1, 2, 1), (2, 3, 5), (3, 4, 1), (4, 5, 5), (0, 5, 2)], 0, 5),
        (6, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 4, 4), (4, 5, 4), (0, 2, 4), (2, 4, 4)], 0, 5),
        (6, [(0, 1, 7), (1, 2, 7), (2, 3, 7), (3, 4, 7), (4, 5, 7), (0, 3, 7), (3, 5, 7)], 0, 5),
    ]

def gen_large(rng):
    graphs = []
    for _ in range(3):
        n = 2000
        m = 20000
        edges = []
        seen = set()

        for i in range(n - 1):
            edges.append((i, i + 1, rng.randint(0, 10 ** 9)))
            seen.add((i, i + 1))

        while len(edges) < m:
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u == v:
                continue
            if (u, v) in seen:
                continue
            seen.add((u, v))
            edges.append((u, v, rng.randint(0, 10 ** 9)))

        graphs.append((n, edges, 0, n - 1))
    return graphs
