SPEC = '''
cost_scaling_bounded_min_cost_path

Signature:
cost_scaling_bounded_min_cost_path(n, edges, vertex_capacity, source, sink, min_edges, max_edges)

Input:
- n: number of vertices, indexed 0..n-1.
- edges: list of (u, v, cost, capacity), a simple directed graph (at most one edge per ordered pair).
- vertex_capacity: list of length n, nonnegative integers.
- source and sink: vertex indices.
- min_edges and max_edges: integers with 0 <= min_edges <= max_edges.

Rules:
- A path is a simple path from source to sink: no repeated vertices.
- The path length is the number of edges and must satisfy min_edges <= length <= max_edges.
- An edge may be used only if its capacity >= 1.
- A vertex may be used only if its vertex_capacity >= 1.
- Edge costs are nonnegative.
- Among all feasible paths, minimize cost; break ties by smaller length; break ties by lexicographically smaller vertex list.
- Return (cost, length, path), where path is a list of vertex indices.
- Return None if no feasible path exists.

Input limits:
- 1 <= n <= 150
- 0 <= len(edges) <= 2500
- 0 <= min_edges <= max_edges <= 15
- 0 <= cost <= 10^9
- 0 <= capacity <= 10^9
- 0 <= vertex_capacity[i] <= 10^9
- The solution must handle the largest sizes in about one second.

Worked example:
cost_scaling_bounded_min_cost_path(
    3,
    [(0, 1, 4, 1), (1, 2, 3, 1), (0, 2, 10, 1)],
    [1, 1, 1],
    0, 2, 0, 2
)
returns (7, 2, [0, 1, 2]).
'''

ENTRY = "cost_scaling_bounded_min_cost_path"

def brute(n, edges, vertex_capacity, source, sink, min_edges, max_edges):
    if min_edges > max_edges:
        return None
    if vertex_capacity[source] < 1:
        return None
    if source == sink:
        if min_edges <= 0 <= max_edges:
            return (0, 0, [source])
        return None

    adj = {}
    for u, v, cost, capacity in edges:
        if capacity < 1:
            continue
        adj.setdefault(u, []).append((v, cost))

    best = None
    path = []
    visited = [False] * n

    def dfs(u, cost, length):
        nonlocal best
        if u == sink:
            if min_edges <= length <= max_edges:
                cand = (cost, length, tuple(path))
                if best is None or cand < best:
                    best = cand
            return
        if length == max_edges:
            return
        for v, c in adj.get(u, ()):
            if visited[v]:
                continue
            if vertex_capacity[v] < 1:
                continue
            visited[v] = True
            path.append(v)
            dfs(v, cost + c, length + 1)
            path.pop()
            visited[v] = False

    visited[source] = True
    path.append(source)
    dfs(source, 0, 0)

    if best is None:
        return None
    cost, length, path_tuple = best
    return (cost, length, list(path_tuple))

def gen_small(rng):
    return [
        (2, [(0, 1, 5, 1)], [1, 1], 0, 1, 0, 1),
        (2, [], [1, 1], 0, 1, 0, 1),
        (1, [], [1], 0, 0, 0, 0),
        (1, [], [0], 0, 0, 0, 0),
        (3, [(0, 1, 1, 1), (1, 2, 1, 1)], [1, 1, 1], 0, 2, 2, 2),
        (3, [(0, 1, 1, 1), (1, 2, 1, 1)], [1, 1, 1], 0, 2, 3, 3),
        (3, [(0, 1, 1, 1), (1, 2, 1, 1)], [1, 1, 1], 0, 2, 0, 1),
        (3, [(0, 1, 1, 1), (1, 2, 1, 1)], [1, 1, 1], 0, 2, 0, 2),
        (3, [(0, 1, 1, 0), (1, 2, 1, 1)], [1, 1, 1], 0, 2, 0, 2),
        (3, [(0, 1, 1, 1), (1, 2, 1, 1)], [1, 0, 1], 0, 2, 0, 2),
        (4, [(0, 1, 10, 1), (0, 2, 1, 1), (2, 3, 1, 1), (1, 3, 1, 1)], [1, 1, 1, 1], 0, 3, 0, 2),
        (4, [(0, 1, 5, 1), (0, 2, 5, 1), (1, 3, 0, 1), (2, 3, 0, 1)], [1, 1, 1, 1], 0, 3, 2, 2),
        (3, [(0, 1, 0, 1), (1, 0, 0, 1), (1, 2, 1, 1)], [1, 1, 1], 0, 2, 0, 3),
        (2, [(0, 0, 0, 5), (0, 1, 3, 1)], [1, 1], 0, 1, 0, 2),
        (2, [(0, 1, 1, 1)], [1, 1], 0, 1, 0, 0),
        (2, [(0, 1, 1, 1)], [1, 1], 0, 1, 2, 1),
        (1, [], [1], 0, 0, 0, 0),
        (1, [], [1], 0, 0, 1, 0),
        (2, [(0, 1, 7, 100)], [1, 1], 0, 1, 0, 1),
        (2, [(0, 1, 7, 1)], [100, 100], 0, 1, 0, 1),
        (3, [(0, 1, 0, 1), (1, 2, 0, 1)], [1, 1, 1], 0, 2, 0, 2),
        (4, [(0, 1, 1, 1), (1, 2, 1, 1), (2, 3, 1, 1), (0, 3, 10, 1)], [1, 1, 1, 1], 0, 3, 1, 3),
        (4, [(0, 3, 1, 1), (0, 1, 100, 1), (1, 2, 100, 1), (2, 3, 100, 1)], [1, 1, 1, 1], 0, 3, 3, 3),
        (3, [(0, 1, 1, 1), (1, 2, 1, 1)], [1, 1, 0], 0, 2, 0, 2),
        (2, [(0, 1, 1, 1)], [0, 1], 0, 1, 0, 1),
        (2, [(0, 1, 1, 1)], [1, 0], 0, 1, 0, 1),
        (5, [(0, 1, 2, 1), (1, 2, 2, 1), (2, 3, 2, 1), (3, 4, 2, 1), (0, 4, 100, 1)], [1, 1, 1, 1, 1], 0, 4, 0, 4),
        (5, [(0, 1, 2, 1), (1, 2, 2, 1), (2, 3, 2, 1), (3, 4, 2, 1), (0, 4, 100, 1)], [1, 1, 1, 1, 1], 0, 4, 0, 3),
        (4, [(0, 1, 5, 1), (0, 2, 5, 1), (1, 2, 1, 1), (2, 3, 5, 1), (1, 3, 5, 1)], [1, 1, 1, 1], 0, 3, 0, 2),
        (4, [(0, 1, 5, 1), (0, 2, 5, 1), (1, 2, 1, 1), (2, 3, 5, 1), (1, 3, 5, 1)], [1, 1, 1, 1], 0, 3, 0, 1),
    ]

def gen_large(rng):
    result = []
    for _ in range(3):
        n = 150
        t = n - 1
        edges = []
        seen = set()

        def add(u, v):
            if u >= v or (u, v) in seen:
                return False
            seen.add((u, v))
            edges.append((u, v, rng.randint(1, 1000), rng.randint(1, 5)))
            return True

        for i in range(14):
            add(i, i + 1)
        add(14, t)

        while len(edges) < 2500:
            u = rng.randrange(n)
            v = rng.randrange(n)
            add(u, v)

        vertex_capacity = [rng.randint(1, 3) for _ in range(n)]
        result.append((n, edges, vertex_capacity, 0, t, 0, 15))
    return result
