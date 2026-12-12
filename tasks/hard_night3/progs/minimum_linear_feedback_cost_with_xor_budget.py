import random

SPEC = '''
minimum_linear_feedback_cost_with_xor_budget(n, edges, source, sink, initial_weights, flip_values, costs, budget)

Given a directed acyclic graph on nodes 0..n-1, with source and sink, each edge e=(u,v) has an initial xor weight initial_weights[e] in {0,1,2,3}. Each node i has a flip value flip_values[i] in {1,2,3} and a nonnegative integer cost costs[i]. Relabeling node i toggles the xor weight of every incident edge by XOR with flip_values[i]. The xor of a source-to-sink path is the XOR of the weights of its edges. Choose a set of nodes to relabel minimizing the sum of their costs so that every source-to-sink path has xor at most budget. Return the minimum cost, or -1 if no relabeling works.

Input limits: 1 <= n <= 80, edges are forward edges (u < v), at most about 300 edges, weights/flip values/budget are in {0,1,2,3}, costs are nonnegative integers up to 100. The solution must handle the largest inputs in about a second.

Worked example:
minimum_linear_feedback_cost_with_xor_budget(2, [(0, 1)], 0, 1, [3], [2, 2], [5, 7], 1)
returns 5, because flipping node 0 toggles the only edge by 2, changing its weight from 3 to 1, which is at most budget 1.
'''

ENTRY = "minimum_linear_feedback_cost_with_xor_budget"

def brute(n, edges, source, sink, initial_weights, flip_values, costs, budget):
    adj = [[] for _ in range(n)]
    for idx, (u, v) in enumerate(edges):
        adj[u].append((v, idx))

    best = None
    for mask in range(1, 1 << n):
        w = list(initial_weights)
        cost = 0
        for i in range(n):
            if (mask >> i) & 1:
                cost += costs[i]
                fv = flip_values[i]
                for idx, (u, v) in enumerate(edges):
                    if u == i or v == i:
                        w[idx] ^= fv

        ok = True

        def dfs(u, x):
            nonlocal ok
            if not ok:
                return
            if u == sink:
                if x > budget:
                    ok = False
                return
            for v, idx in adj[u]:
                dfs(v, x ^ w[idx])

        dfs(source, 0)
        if ok:
            if best is None or cost < best:
                best = cost

    if best is None:
        return -1
    return best

def _random_dag(rng, n, density):
    edges = []
    for u in range(n):
        for v in range(u + 1, n):
            if rng.random() < density:
                edges.append((u, v))
    return edges

def gen_small(rng):
    cases = [
        (1, [], 0, 0, [], [0], [0], 0),
        (2, [(0, 1)], 0, 1, [0], [1, 1], [0, 0], 0),
        (2, [(0, 1)], 0, 1, [3], [2, 2], [5, 7], 1),
        (3, [(0, 1), (1, 2)], 0, 2, [1, 2], [1, 2, 3], [3, 4, 5], 3),
        (3, [(0, 2), (0, 1), (1, 2)], 0, 2, [3, 1, 2], [1, 1, 1], [0, 0, 0], 0),
        (4, [(0, 1), (0, 2), (1, 3), (2, 3)], 0, 3, [2, 2, 1, 1], [3, 3, 3, 3], [1, 2, 3, 4], 3),
        (5, [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)], 0, 4, [1, 2, 3, 1, 2], [1, 2, 3, 1, 2], [2, 0, 4, 1, 3], 2),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 6)
        edges = _random_dag(rng, n, 0.35)
        weights = [rng.randint(0, 3) for _ in edges]
        flips = [rng.randint(1, 3) for _ in range(n)]
        costs = [rng.randint(0, 5) for _ in range(n)]
        budget = rng.randint(0, 3)
        cases.append((n, edges, 0, n - 1, weights, flips, costs, budget))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 80
        edges = _random_dag(rng, n, 0.04)
        edge_set = set(edges)
        for i in range(n - 1):
            if (i, i + 1) not in edge_set:
                edges.append((i, i + 1))
                edge_set.add((i, i + 1))
        weights = [rng.randint(0, 3) for _ in edges]
        flips = [rng.randint(1, 3) for _ in range(n)]
        costs = [rng.randint(0, 50) for _ in range(n)]
        budget = rng.randint(0, 3)
        cases.append((n, edges, 0, n - 1, weights, flips, costs, budget))
    return cases
