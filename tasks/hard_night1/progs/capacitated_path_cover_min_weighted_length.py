import random

SPEC = '''
capacitated_path_cover_min_weighted_length(n, edges, start_weights, edge_costs, edge_budgets)

Find a path cover of a directed acyclic graph minimizing total weighted path length.

Input:
- n: number of nodes, labeled 0..n-1.
- edges: list of [u, v], where u and v are node labels. The graph is a DAG.
- start_weights: list of n nonnegative integers. For a path, the cost of the path includes start_weights[first], where first is the node where the path starts.
- edge_costs: list of len(edges) nonnegative integers. Traversing edge e costs edge_costs[e].
- edge_budgets: list of len(edges) nonnegative integers. Edge e may be chosen only if edge_budgets[e] >= 1.

A chosen set S of edges is valid iff, in the subgraph induced by S, every node has indegree at most 1 and outdegree at most 1. Since the graph is a DAG, S is then a disjoint union of paths; isolated nodes are paths of length zero.

For each path P in S, let first(P) be the node with indegree 0 in S. The weight of P is:
    start_weights[first(P)] + sum(edge_costs[e] for e in P)
The total weighted path length is the sum of the weights of all paths.

Return the minimum possible total weighted path length as an integer.

Limits:
- 0 <= n <= 120.
- len(edges) <= 600.
- All weights are nonnegative integers <= 10**9.
- edge_budgets are nonnegative integers; an edge is usable iff its budget is at least 1.
- The three largest tests must be solved in about one second total.

Worked example:
    capacitated_path_cover_min_weighted_length(
        3,
        [[0, 1], [1, 2]],
        [10, 5, 5],
        [1, 1],
        [1, 1]
    )
returns 12, using the single path 0 -> 1 -> 2 with weight 10 + 1 + 1 = 12.
'''

ENTRY = "capacitated_path_cover_min_weighted_length"


def brute(n, edges, start_weights, edge_costs, edge_budgets):
    m = len(edges)
    best = None
    for mask in range(1 << m):
        indeg = [0] * n
        outdeg = [0] * n
        succ = {}
        ok = True
        for idx in range(m):
            if not ((mask >> idx) & 1):
                continue
            if edge_budgets[idx] < 1:
                ok = False
                break
            u, v = edges[idx]
            if outdeg[u] >= 1 or indeg[v] >= 1:
                ok = False
                break
            outdeg[u] += 1
            indeg[v] += 1
            succ[u] = (v, edge_costs[idx])
        if not ok:
            continue
        total = 0
        for s in range(n):
            if indeg[s] != 0:
                continue
            cur = s
            path_weight = start_weights[s]
            while cur in succ:
                v, ec = succ[cur]
                path_weight += ec
                cur = v
            total += path_weight
        if best is None or total < best:
            best = total
    return best


def gen_small(rng):
    cases = [
        (0, [], [], [], []),
        (1, [], [5], [], []),
        (2, [[0, 1]], [10, 5], [1], [1]),
        (2, [], [3, 7], [], []),
        (2, [[0, 1]], [1, 1], [1], [1]),
        (2, [[0, 1]], [10 ** 9, 10 ** 9], [10 ** 9], [1]),
        (3, [[0, 1], [1, 2]], [10, 5, 5], [1, 1], [1, 1]),
        (3, [[0, 1], [1, 2]], [1, 2, 3], [10, 20], [0, 1]),
        (3, [[0, 1], [1, 2]], [1, 2, 3], [10, 20], [1, 0]),
        (4, [[0, 2], [1, 2], [2, 3]], [1, 2, 3, 4], [1, 1, 1], [1, 1, 1]),
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [1, 2, 3, 4, 5], [100, 100, 100, 100], [1, 1, 1, 1]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [100, 1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]),
        (4, [[0, 1], [1, 2], [2, 3]], [0, 0, 0, 0], [5, 5, 5], [1, 1, 1]),
        (4, [[0, 1], [1, 2], [2, 3]], [9, 9, 9, 9], [0, 0, 0], [1, 1, 1]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 5)
        edges = []
        costs = []
        budgets = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.35:
                    edges.append([i, j])
                    costs.append(rng.randint(0, 9))
                    budgets.append(rng.choice([0, 1]))
        start_weights = [rng.randint(0, 9) for _ in range(n)]
        cases.append((n, edges, start_weights, costs, budgets))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120
        edges = []
        costs = []
        budgets = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.06:
                    edges.append([i, j])
                    costs.append(rng.randint(1, 1000))
                    budgets.append(1 if rng.random() < 0.95 else 0)
        while len(edges) < 350:
            i = rng.randrange(n - 1)
            j = rng.randrange(i + 1, n)
            if not any(a == i and b == j for a, b in edges):
                edges.append([i, j])
                costs.append(rng.randint(1, 1000))
                budgets.append(1)
        start_weights = [rng.randint(0, 1000) for _ in range(n)]
        cases.append((n, edges, start_weights, costs, budgets))
    return cases
