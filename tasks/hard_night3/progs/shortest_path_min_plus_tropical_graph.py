SPEC = '''shortest_path_min_plus_tropical_graph(n, edges, source, targets)

Compute shortest distances in a sparse directed min-plus tropical graph from source to many targets.

Arguments:
- n: number of vertices, integers 0 through n-1.
- edges: list of (u, v, w), meaning a directed edge from u to v with nonnegative integer weight w. Parallel edges and self-loops are allowed.
- source: a valid vertex index.
- targets: list of valid vertex indices.

Return value:
- A list with the same length as targets. For each target, return the minimum total weight of a directed path from source to that target, or None if no path exists.

Rules:
- Weights are nonnegative integers, at most 10^9.
- The graph may contain cycles.
- Return plain Python literals only: int, float, str, bool, None, list, tuple, dict.
- Do not modify the input lists.

Input size limits:
- 1 <= n <= 20000.
- 0 <= len(edges) <= 60000.
- 1 <= len(targets) <= 1000.
- Weights are nonnegative integers <= 10^9.
- The solution must handle the largest sizes in about one second.

Worked example:
shortest_path_min_plus_tropical_graph(
    4,
    [(0, 1, 2), (1, 2, 3), (0, 2, 10), (2, 3, 1)],
    0,
    [2, 3]
)
returns [5, 6]
because the best path to 2 is 0 -> 1 -> 2 with weight 2 + 3 = 5, and the best path to 3 is 0 -> 1 -> 2 -> 3 with weight 2 + 3 + 1 = 6.
'''

ENTRY = "shortest_path_min_plus_tropical_graph"

def brute(n, edges, source, targets):
    dist = [None] * n
    dist[source] = 0
    for _ in range(n - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] is not None:
                nd = dist[u] + w
                if dist[v] is None or nd < dist[v]:
                    dist[v] = nd
                    changed = True
        if not changed:
            break
    return [dist[t] for t in targets]

def gen_small(rng):
    cases = [
        (1, [], 0, [0]),
        (2, [], 0, [1]),
        (2, [(0, 1, 5)], 0, [1]),
        (3, [(0, 1, 1), (1, 2, 2), (0, 2, 10)], 0, [2]),
        (3, [(0, 1, 4), (1, 2, 4), (0, 2, 8)], 0, [2]),
        (4, [(0, 1, 1), (0, 2, 1), (1, 3, 1), (2, 3, 1)], 0, [3]),
        (3, [(0, 0, 5)], 0, [0]),
        (4, [(0, 1, 2), (1, 2, 2), (2, 3, 2), (0, 3, 100)], 0, [3]),
        (5, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1)], 0, [4]),
        (3, [(0, 1, 0), (1, 2, 0)], 0, [2]),
        (2, [(0, 1, 0), (1, 0, 0)], 0, [1, 0]),
        (4, [(0, 1, 3), (1, 2, 3), (2, 3, 3), (0, 3, 10)], 0, [3]),
        (3, [(0, 1, 7), (1, 0, 7), (1, 2, 1)], 0, [2]),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (0, 2, 100), (1, 3, 100)], 0, [3]),
        (5, [(0, 1, 2), (1, 2, 2), (2, 3, 2), (3, 4, 2), (0, 4, 100)], 0, [4]),
        (3, [(0, 1, 1), (1, 2, 1), (2, 1, 1)], 0, [2]),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 2, 1)], 0, [3]),
        (2, [(0, 1, 1), (1, 0, 1)], 1, [0]),
        (3, [(0, 1, 1), (1, 2, 1)], 2, [0]),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 1)], 0, [3]),
        (3, [(0, 1, 1), (0, 2, 2), (1, 2, 1)], 0, [2]),
        (5, [(0, 2, 1), (2, 4, 1), (0, 1, 5), (1, 3, 5), (3, 4, 5)], 0, [4]),
        (6, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1)], 0, [5]),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (0, 3, 4)], 0, [3]),
        (3, [(0, 1, 9), (1, 2, 9), (0, 2, 18)], 0, [2]),
    ]
    for _ in range(12):
        n = rng.randint(1, 5)
        edges = []
        for _ in range(rng.randint(0, 8)):
            u = rng.randint(0, n - 1)
            v = rng.randint(0, n - 1)
            w = rng.randint(0, 9)
            edges.append((u, v, w))
        source = rng.randint(0, n - 1)
        targets = [rng.randint(0, n - 1) for _ in range(rng.randint(1, 3))]
        cases.append((n, edges, source, targets))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        edges = []
        for i in range(n - 1):
            edges.append((i, i + 1, 1))
        for _ in range(40000):
            u = rng.randint(0, n - 1)
            v = rng.randint(0, n - 1)
            w = rng.randint(1, 100)
            edges.append((u, v, w))
        source = 0
        targets = rng.sample(list(range(n)), 1000)
        cases.append((n, edges, source, targets))
    return cases
