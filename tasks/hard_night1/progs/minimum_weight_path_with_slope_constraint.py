SPEC = '''
minimum_weight_path_with_slope_constraint(n, edges)

You are given a directed acyclic graph with nodes 0, 1, ..., n-1. The edges list contains [u, v, weight, slope], where 0 <= u < v < n, so every edge goes from a lower-numbered node to a higher-numbered node and the graph is acyclic. weight is a nonnegative integer and slope is an integer.

A path is a sequence of nodes starting at 0 and ending at n-1, following edges. The slopes of a path are the slopes of its edges, in order. A path is valid if its edge slopes are nonincreasing: for consecutive edges e_i and e_{i+1}, slope(e_{i+1}) <= slope(e_i).

Return a tuple (cost, path): the minimum total weight over all valid paths from 0 to n-1, and the lexicographically smallest node-index path among those achieving the minimum cost. If n == 1, return (0, [0]). If no valid path exists, return (-1, []).

Input size limits: 1 <= n <= 180, 0 <= len(edges) <= 2600, 0 <= u < v < n, 0 <= weight <= 1000000000, 0 <= slope <= 7. The solution must handle the largest inputs in about one second.

Worked example: n = 3, edges = [[0, 1, 5, 3], [1, 2, 4, 2], [0, 2, 20, 1]]. The path 0 -> 1 -> 2 has slopes 3, 2, which are nonincreasing, and cost 9. The path 0 -> 2 has slope 1 and cost 20. The minimum cost is 9, so the return value is (9, [0, 1, 2]).
'''

ENTRY = "minimum_weight_path_with_slope_constraint"

def brute(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, weight, slope in edges:
        adj[u].append((v, weight, slope))

    if n == 1:
        return (0, [0])

    best = None

    def dfs(node, cost, path, previous_slope):
        nonlocal best
        if node == n - 1:
            candidate = (cost, tuple(path))
            if best is None or candidate < best:
                best = candidate
            return
        for v, weight, slope in adj[node]:
            if previous_slope is not None and slope > previous_slope:
                continue
            dfs(v, cost + weight, path + [v], slope)

    dfs(0, 0, [0], None)
    if best is None:
        return (-1, [])
    return (best[0], list(best[1]))

def gen_small(rng):
    cases = [
        (1, []),
        (2, []),
        (2, [[0, 1, 5, 0]]),
        (2, [[0, 1, 5, 7]]),
        (3, [[0, 1, 1, 2], [1, 2, 1, 2]]),
        (3, [[0, 1, 1, 1], [1, 2, 1, 2]]),
        (3, [[0, 1, 1, 2], [1, 2, 1, 1]]),
        (3, [[0, 1, 1, 5], [1, 2, 1, 5], [0, 2, 10, 0]]),
        (4, [[0, 1, 1, 3], [1, 2, 1, 2], [2, 3, 1, 1]]),
        (4, [[0, 1, 1, 1], [1, 2, 1, 2], [2, 3, 1, 3]]),
        (4, [[0, 2, 5, 4], [2, 3, 5, 4], [0, 1, 100, 0], [1, 3, 100, 0]]),
        (3, [[0, 1, 2, 0], [1, 2, 2, 0], [0, 2, 100, 0]]),
        (3, [[0, 1, 5, 1], [1, 2, 5, 1], [0, 2, 10, 1]]),
        (4, [[0, 1, 1, 2], [1, 3, 1, 2], [0, 2, 100, 0], [2, 3, 1, 0]]),
        (4, [[0, 1, 1, 0], [1, 2, 1, 0], [2, 3, 1, 0], [0, 3, 100, 0]]),
        (5, [[0, 1, 1, 2], [1, 2, 1, 2], [2, 3, 1, 2], [3, 4, 1, 2]]),
        (5, [[0, 1, 1, 0], [1, 2, 1, 1], [2, 3, 1, 2], [3, 4, 1, 3]]),
        (4, [[0, 1, 2, 1], [1, 2, 2, 1], [2, 3, 2, 1], [0, 3, 100, 1]]),
        (4, [[0, 1, 1, 3], [1, 2, 1, 2], [2, 3, 1, 2], [0, 3, 50, 3]]),
        (4, [[0, 1, 1, 0], [1, 2, 1, 0], [2, 3, 1, 1], [0, 3, 50, 0]]),
        (3, [[0, 1, 7, 4], [1, 2, 7, 4], [0, 2, 20, 4]]),
        (4, [[0, 2, 3, 2], [2, 3, 3, 1], [0, 1, 100, 0], [1, 3, 100, 0]]),
    ]
    for _ in range(12):
        n = rng.randint(1, 5)
        edges = []
        for u in range(n - 1):
            for v in range(u + 1, n):
                if rng.random() < 0.35:
                    edges.append([u, v, rng.randint(0, 9), rng.randint(0, 2)])
        cases.append((n, edges))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 180
        edges = []
        seen = set()
        for i in range(n - 1):
            edges.append([i, i + 1, 1, 7])
            seen.add((i, i + 1))
        while len(edges) < 2600:
            u = rng.randrange(n - 1)
            v = rng.randrange(u + 1, n)
            if (u, v) in seen:
                continue
            seen.add((u, v))
            edges.append([u, v, rng.randint(1, 999), rng.randint(0, 7)])
        cases.append((n, edges))
    return cases
