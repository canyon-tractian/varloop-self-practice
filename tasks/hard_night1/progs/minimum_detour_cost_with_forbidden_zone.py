SPEC = '''
minimum_detour_cost_with_forbidden_zone(n, edges, forbidden, source, target, base_cost, depth_penalty)

You are given a directed graph with vertices 0 through n-1. `edges` is a list of [u, v] pairs meaning a directed edge from u to v. `forbidden` lists vertices that may not be visited by the walk. `source` and `target` are vertex indices. `base_cost` is an integer at least 1 and `depth_penalty` is an integer at least 0.

A walk starts at `source`, follows directed edges, and ends at `target`. It may not visit any vertex in `forbidden`. The depth of an edge traversal is the number of edges already taken before that traversal, starting from depth 0. Traversing an edge at depth d costs `base_cost + depth_penalty * d`. The cost of a walk is the sum of the costs of its edge traversals.

Return the least possible cost of a walk from `source` to `target`, or -1 if no such walk exists. If `source == target` and it is not forbidden, return 0. If `source` or `target` is forbidden, return -1.

Input limits: 1 <= n <= 220, 0 <= len(edges) <= 2500, 0 <= len(forbidden) <= n, 0 <= source,target < n, 1 <= base_cost <= 1000, 0 <= depth_penalty <= 1000. The solution must handle the largest sizes in about a second.

Worked example: minimum_detour_cost_with_forbidden_zone(4, [[0,1],[1,2],[2,3],[1,3]], [2], 0, 3, 10, 1) returns 21. The only valid route is 0 -> 1 -> 3: edge 0->1 costs 10 at depth 0, and edge 1->3 costs 10 + 1*1 = 11 at depth 1, for a total of 21.
'''

ENTRY = "minimum_detour_cost_with_forbidden_zone"

def brute(n, edges, forbidden, source, target, base_cost, depth_penalty):
    forbidden_set = set(forbidden)
    if source in forbidden_set or target in forbidden_set:
        return -1
    if source == target:
        return 0

    adj = [[] for _ in range(n)]
    for edge in edges:
        u, v = edge
        adj[u].append(v)

    best = None

    def dfs(u, depth, cost, visited):
        nonlocal best
        if u == target:
            if best is None or cost < best:
                best = cost
            return
        for v in adj[u]:
            if v in forbidden_set or v in visited:
                continue
            next_cost = cost + base_cost + depth_penalty * depth
            dfs(v, depth + 1, next_cost, visited | {v})

    dfs(source, 0, 0, {source})
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        (1, [], [], 0, 0, 1, 0),
        (1, [], [0], 0, 0, 1, 0),
        (2, [], [], 0, 1, 3, 2),
        (2, [[0, 1]], [], 0, 1, 1, 0),
        (2, [[0, 1]], [1], 0, 1, 1, 0),
        (3, [[0, 1], [1, 2]], [], 0, 2, 2, 1),
        (3, [[0, 1], [1, 2], [0, 2]], [1], 0, 2, 4, 3),
        (4, [[0, 1], [1, 2], [2, 3], [1, 3]], [2], 0, 3, 10, 1),
        (4, [[0, 1], [1, 2], [2, 3], [0, 3]], [], 0, 3, 1, 100),
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]], [], 0, 3, 5, 2),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4], [0, 4]], [4], 0, 3, 7, 0),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4], [0, 4]], [1], 0, 4, 2, 5),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [0, 5]], [2, 4], 0, 5, 3, 1),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [0, 5]], [1, 2, 3, 4], 0, 5, 3, 1),
        (3, [[0, 1], [1, 0], [1, 2]], [], 0, 2, 1, 0),
        (4, [[0, 1], [1, 0], [1, 2], [2, 3]], [], 0, 3, 1, 0),
    ]

    for _ in range(18):
        n = rng.randint(1, 6)
        edge_set = set()
        for u in range(n):
            for v in range(n):
                if u != v and rng.random() < 0.22:
                    edge_set.add((u, v))
        edges = [[u, v] for u, v in edge_set]
        source = rng.randrange(n)
        target = rng.randrange(n)
        forbidden = [
            i for i in range(n)
            if i != source and i != target and rng.random() < 0.28
        ]
        base_cost = rng.randint(1, 4)
        depth_penalty = rng.randint(0, 3)
        cases.append((n, edges, forbidden, source, target, base_cost, depth_penalty))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 220
        edge_set = set()
        while len(edge_set) < 2400:
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u != v:
                edge_set.add((u, v))
        if (0, n - 1) not in edge_set:
            edge_set.add((0, n - 1))
        edges = [[u, v] for u, v in edge_set]
        forbidden = [i for i in range(1, n - 1) if rng.random() < 0.08]
        cases.append((n, edges, forbidden, 0, n - 1, 1, 1))
    return cases
