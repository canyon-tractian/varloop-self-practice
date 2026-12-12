import random

SPEC = '''
xor_zero_cycle_min_delete_set(n, edges, xor_weights, costs)

Given an undirected simple graph with n vertices (0-based) and m edges, each edge i has an integer xor weight xor_weights[i] and a positive integer deletion cost costs[i]. A cycle is a simple cycle in the remaining graph. A cycle has xor weight equal to the bitwise XOR of the xor weights of its edges. A zero-xor cycle is a cycle whose xor weight is 0.

Return a tuple (min_cost, deleted_indices), where deleted_indices is the sorted list of edge indices whose deletion makes every remaining cycle non-zero-xor, and min_cost is the minimum total deletion cost. If several minimum-cost deletion sets exist, return the lexicographically smallest sorted list of edge indices. If no deletion is needed, return (0, []).

Rules:
- edges contains m [u, v] pairs with 0 <= u < v < n, no duplicate edges, and no self loops.
- xor_weights and costs have length m.
- xor_weights are nonnegative integers up to 2**31 - 1.
- costs are positive integers up to 10**9.
- Input size limits: 0 <= n <= 80, 0 <= m <= 140. A solution must handle the largest inputs in about one second.
- brute force is not acceptable for the large inputs.

Worked example:
xor_zero_cycle_min_delete_set(3, [[0, 1], [1, 2], [2, 0]], [1, 2, 3], [5, 7, 9])
returns (5, [0]), because the triangle has xor weight 1 ^ 2 ^ 3 = 0, and deleting edge 0 costs 5.
'''

ENTRY = "xor_zero_cycle_min_delete_set"


def brute(n, edges, xor_weights, costs):
    m = len(edges)

    def has_zero_cycle(deleted):
        adj = [[] for _ in range(n)]
        deleted_set = set(deleted)
        for i, (u, v) in enumerate(edges):
            if i in deleted_set:
                continue
            w = xor_weights[i]
            adj[u].append((v, w))
            adj[v].append((u, w))

        def dfs(u, xor, path, visited):
            for v, w in adj[u]:
                if v == path[0] and len(path) >= 3:
                    if (xor ^ w) == 0:
                        return True
                elif not visited[v]:
                    visited[v] = True
                    path.append(v)
                    if dfs(v, xor ^ w, path, visited):
                        return True
                    path.pop()
                    visited[v] = False
            return False

        for s in range(n):
            visited = [False] * n
            visited[s] = True
            path = [s]
            if dfs(s, 0, path, visited):
                return True
        return False

    best_cost = None
    best_set = None
    for mask in range(1 << m):
        deleted = [i for i in range(m) if (mask >> i) & 1]
        if has_zero_cycle(deleted):
            continue
        cost = sum(costs[i] for i in deleted)
        cand = tuple(deleted)
        if best_cost is None or cost < best_cost or (cost == best_cost and cand < best_set):
            best_cost = cost
            best_set = cand
    if best_cost is None:
        return (0, [])
    return (best_cost, list(best_set))


def gen_small(rng):
    manual = [
        (0, [], [], []),
        (1, [], [], []),
        (2, [[0, 1]], [5], [3]),
        (3, [[0, 1], [1, 2], [2, 0]], [1, 2, 3], [5, 7, 9]),
        (3, [[0, 1], [1, 2], [2, 0]], [1, 1, 1], [5, 7, 9]),
        (4, [[0, 1], [1, 2], [2, 3], [3, 0]], [1, 2, 3, 0], [4, 6, 8, 10]),
        (4, [[0, 1], [1, 2], [2, 3], [3, 0]], [1, 2, 3, 1], [4, 6, 8, 10]),
        (4, [[0, 1], [1, 2], [2, 0], [2, 3]], [1, 2, 3, 5], [2, 3, 4, 6]),
        (5, [[0, 1], [1, 2], [2, 0], [2, 3], [3, 4], [4, 2]], [1, 2, 3, 4, 5, 7], [1, 2, 3, 4, 5, 6]),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 0]], [0, 0, 0, 0, 0, 0], [9, 8, 7, 6, 5, 4]),
        (4, [[0, 1], [1, 2], [2, 3], [3, 0], [0, 2]], [1, 2, 3, 0, 1], [3, 4, 5, 6, 7]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0]], [2, 2, 2, 2, 2], [1, 2, 3, 4, 5]),
        (3, [[0, 1], [1, 2], [2, 0]], [1, 2, 3], [5, 5, 9]),
    ]
    out = list(manual)
    while len(out) < 34:
        n = rng.randint(2, 6)
        possible = [(i, j) for i in range(n) for j in range(i + 1, n)]
        m = rng.randint(0, min(8, len(possible)))
        if m == 0:
            edges = []
        else:
            edges = [list(e) for e in rng.sample(possible, m)]
        weights = [rng.randint(0, 7) for _ in range(m)]
        costs = [rng.randint(1, 20) for _ in range(m)]
        out.append((n, edges, weights, costs))
    return out


def gen_large(rng):
    n = 80
    m = 140
    possible = [(i, j) for i in range(n) for j in range(i + 1, n)]
    out = []
    for _ in range(3):
        edges = [list(e) for e in rng.sample(possible, m)]
        weights = [rng.randint(0, 2 ** 31 - 1) for _ in range(m)]
        costs = [rng.randint(1, 10 ** 9) for _ in range(m)]
        out.append((n, edges, weights, costs))
    return out
