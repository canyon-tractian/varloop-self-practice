import itertools

SPEC = '''
bipartite_matching_with_token_bandwidth(n, m, edges, lcap, rcap)

You are given a bipartite graph with left nodes 0..n-1 and right nodes 0..m-1.
edges is a list of [u, v, c] triples, where 0 <= u < n, 0 <= v < m, and c is an integer token cost in [0, 10**9].
Each ordered pair (u, v) appears at most once. lcap[u] is the required number of times left node u must be used, with 1 <= lcap[u] <= m. rcap[v] is the maximum number of times right node v may be used, with 1 <= rcap[v] <= n.

Choose a simple set of edges such that every left node u has degree exactly lcap[u], and every right node v has degree at most rcap[v]. The token cost of a chosen assignment is the maximum c over the chosen edges; if no edges are chosen, the cost is 0.

Return the minimum possible token cost over all valid assignments. Return -1 if no valid assignment exists.

Input limits: 0 <= n, m <= 80, at most n*m edges, and the solution must handle the largest sizes in about a second.

Worked example:
bipartite_matching_with_token_bandwidth(2, 2, [[0, 0, 4], [0, 1, 8], [1, 0, 6], [1, 1, 2]], [1, 1], [1, 1])
returns 4, using edges (0, 0, 4) and (1, 1, 2), whose maximum token cost is 4.
'''

ENTRY = "bipartite_matching_with_token_bandwidth"

def brute(n, m, edges, lcap, rcap):
    cost = {}
    for e in edges:
        u, v, c = e
        key = (u, v)
        if key not in cost or c < cost[key]:
            cost[key] = c

    total = sum(lcap)
    edge_list = list(cost.items())
    best = None

    for combo in itertools.combinations(edge_list, total):
        deg_l = [0] * n
        deg_r = [0] * m
        mx = 0
        ok = True
        for (u, v), c in combo:
            deg_l[u] += 1
            deg_r[v] += 1
            if deg_l[u] > lcap[u] or deg_r[v] > rcap[v]:
                ok = False
                break
            if c > mx:
                mx = c
        if not ok:
            continue
        if all(deg_l[i] == lcap[i] for i in range(n)):
            if best is None or mx < best:
                best = mx

    return -1 if best is None else best

def gen_small(rng):
    cases = [
        (0, 0, [], [], []),
        (1, 1, [], [1], [1]),
        (1, 1, [[0, 0, 0]], [1], [1]),
        (1, 1, [[0, 0, 10**9]], [1], [1]),
        (2, 2, [[0, 0, 5], [0, 1, 5], [1, 0, 5], [1, 1, 5]], [1, 1], [1, 1]),
        (2, 2, [[0, 0, 4], [0, 1, 8], [1, 0, 6], [1, 1, 2]], [1, 1], [1, 1]),
        (1, 2, [[0, 0, 4], [0, 1, 9]], [2], [1, 1]),
        (2, 1, [[0, 0, 1], [1, 0, 2]], [1, 1], [1]),
        (2, 2, [[0, 0, 10], [1, 0, 20]], [1, 1], [1, 1]),
        (2, 2, [[0, 0, 1], [0, 1, 2], [1, 0, 3]], [1, 1], [1, 1]),
        (3, 2, [[0, 0, 7], [1, 0, 1], [2, 1, 5], [0, 1, 9]], [1, 1, 1], [1, 1]),
        (2, 3, [[0, 0, 3], [0, 1, 4], [1, 1, 2], [1, 2, 8]], [1, 1], [1, 1, 1]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 3)
        m = rng.randint(1, 3)
        lcap = [rng.randint(1, m) for _ in range(n)]
        rcap = [rng.randint(1, n) for _ in range(m)]
        edges = []
        for u in range(n):
            for v in range(m):
                if rng.random() < 0.7:
                    edges.append([u, v, rng.randint(0, 5)])
        cases.append((n, m, edges, lcap, rcap))
    return cases

def gen_large(rng):
    cases = []

    n = m = 80
    edges = [[u, v, rng.randint(0, 1000)] for u in range(n) for v in range(m)]
    cases.append((n, m, edges, [1] * n, [1] * m))

    n = m = 80
    lcap = [rng.randint(1, 2) for _ in range(n)]
    rcap = [2] * m
    edges = [[u, v, rng.randint(0, 10**6)] for u in range(n) for v in range(m)]
    cases.append((n, m, edges, lcap, rcap))

    n = m = 80
    lcap = [1] * n
    rcap = [rng.randint(1, 3) for _ in range(m)]
    edges = [[u, v, rng.randint(0, 10**9)] for u in range(n) for v in range(m)]
    cases.append((n, m, edges, lcap, rcap))

    return cases
