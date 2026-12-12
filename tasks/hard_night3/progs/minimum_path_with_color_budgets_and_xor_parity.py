import itertools

SPEC = '''
minimum_path_with_color_budgets_and_xor_parity(n, edges, budgets, required_sinks, required_parities, target_parity)

Given a directed acyclic graph with n nodes numbered 0..n-1 and source node 0, choose a set F of edges, each edge used at most once, so that:
1. For every i, there is a path from node 0 to required_sinks[i] in the subgraph induced by F whose xor of parity bits equals required_parities[i].
2. For every color c, the sum of cost over edges in F with color c is at most budgets[c].
3. The xor of parity bits over all edges in F equals target_parity.

Return the minimum sum of cost over F. Return -1 if no such F exists.

edges is a list of (u, v, cost, color, parity) with u < v, cost a nonnegative integer, color an integer in [0, len(budgets)-1], and parity in {0, 1}. required_sinks is a list of sink node indices (nodes with no outgoing edge). required_parities has the same length as required_sinks and contains bits. target_parity is a bit.

Limits: n <= 14, len(edges) <= 30, len(budgets) <= 3, budgets[c] <= 2, len(required_sinks) <= 3, cost <= 20. A solution must handle the largest instances in about a second.

Worked example: n=3, edges=[(0, 1, 4, 0, 0), (1, 2, 3, 1, 1), (0, 2, 10, 0, 1)], budgets=[5, 5], required_sinks=[2], required_parities=[1], target_parity=1. Return 7, using edges (0, 1, 4, 0, 0) and (1, 2, 3, 1, 1).
'''

ENTRY = "minimum_path_with_color_budgets_and_xor_parity"


def brute(n, edges, budgets, required_sinks, required_parities, target_parity):
    m = len(edges)
    best = None
    for size in range(m + 1):
        for idxs in itertools.combinations(range(m), size):
            adj = [[] for _ in range(n)]
            color_sum = [0] * len(budgets)
            total_parity = 0
            cost = 0
            ok = True
            for idx in idxs:
                u, v, w, c, p = edges[idx]
                adj[u].append((v, w, c, p))
                color_sum[c] += w
                total_parity ^= p
                cost += w
                if color_sum[c] > budgets[c]:
                    ok = False
                    break
            if not ok:
                continue
            if total_parity != target_parity:
                continue
            parity_sets = [set() for _ in range(n)]
            parity_sets[0].add(0)
            for u in range(n):
                if not parity_sets[u]:
                    continue
                for v, w, c, p in adj[u]:
                    target = parity_sets[v]
                    for bit in parity_sets[u]:
                        target.add(bit ^ p)
            ok = True
            for t, req in zip(required_sinks, required_parities):
                if req not in parity_sets[t]:
                    ok = False
                    break
            if not ok:
                continue
            if best is None or cost < best:
                best = cost
    return -1 if best is None else best


def _random_small(rng):
    n = rng.randint(2, 6)
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    edges = []
    for i, j in pairs:
        if rng.random() < 0.32:
            edges.append((i, j, rng.randint(0, 6), rng.randint(0, 1), rng.randint(0, 1)))
    colors = 2 if rng.random() < 0.5 else 1
    budgets = [rng.randint(0, 2) for _ in range(colors)]
    edges = [(u, v, w, c % len(budgets), p) for u, v, w, c, p in edges]
    outgoing = [False] * n
    for u, v, w, c, p in edges:
        outgoing[u] = True
    sinks = [i for i in range(n) if not outgoing[i]]
    if not sinks:
        sinks = [n - 1]
    k = rng.randint(1, min(2, len(sinks)))
    required_sinks = rng.sample(sinks, k)
    required_parities = [rng.randint(0, 1) for _ in required_sinks]
    target_parity = rng.randint(0, 1)
    return (n, edges, budgets, required_sinks, required_parities, target_parity)


def gen_small(rng):
    edge_cases = [
        (1, [], [0], [0], [0], 0),
        (1, [], [0], [0], [1], 0),
        (2, [(0, 1, 5, 0, 0)], [10], [1], [0], 0),
        (2, [(0, 1, 5, 0, 0)], [10], [1], [0], 1),
        (2, [(0, 1, 5, 0, 1)], [10], [1], [0], 0),
        (2, [(0, 1, 5, 0, 1)], [10], [1], [1], 1),
        (2, [(0, 1, 5, 0, 0)], [4], [1], [0], 0),
        (3, [(0, 1, 2, 0, 0), (1, 2, 3, 0, 0)], [10], [2], [0], 0),
        (3, [(0, 1, 2, 0, 0), (1, 2, 3, 0, 0), (0, 2, 5, 0, 0)], [10], [2], [0], 0),
        (3, [(0, 1, 0, 0, 1), (1, 2, 0, 0, 1)], [0], [2], [0], 0),
        (4, [(0, 1, 1, 0, 0), (1, 3, 1, 0, 0), (0, 2, 1, 1, 0), (2, 3, 1, 1, 0)], [1, 1], [3], [0], 0),
        (4, [(0, 1, 1, 0, 1), (1, 3, 1, 0, 1), (0, 2, 1, 1, 0), (2, 3, 1, 1, 0)], [1, 1], [3], [0], 0),
        (3, [(0, 1, 7, 0, 1), (1, 2, 7, 0, 1)], [10], [2], [0], 0),
        (3, [(0, 1, 7, 0, 1), (1, 2, 7, 0, 1)], [10], [2], [1], 0),
        (3, [(0, 1, 7, 0, 1), (1, 2, 7, 0, 1)], [10], [2], [0], 1),
        (4, [(0, 1, 1, 0, 0), (1, 2, 1, 0, 0), (2, 3, 1, 0, 0), (0, 3, 10, 0, 0)], [2], [3], [0], 0),
    ]
    return list(edge_cases) + [_random_small(rng) for _ in range(14)]


def _large_instance(rng):
    n = 14
    edges = []
    seen = set()
    while len(edges) < 30:
        u = rng.randint(0, 10)
        v = rng.randint(u + 1, 13)
        if (u, v) in seen:
            continue
        seen.add((u, v))
        edges.append((u, v, rng.randint(1, 20), rng.randint(0, 2), rng.randint(0, 1)))
    budgets = [2, 2, 2]
    required_sinks = [11, 12, 13]
    required_parities = [rng.randint(0, 1) for _ in required_sinks]
    target_parity = rng.randint(0, 1)
    return (n, edges, budgets, required_sinks, required_parities, target_parity)


def gen_large(rng):
    return [_large_instance(rng) for _ in range(3)]
