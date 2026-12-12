SPEC = '''minimum_bottleneck_route_with_ordered_portals(n, source, sink, edges, portals, capacities)

You are given a directed graph with nodes 0..n-1, a source node, and a sink node. `edges` lists ordinary directed edges with infinite capacity. `portals` lists k ordered portal pairs (u_i, v_i), 0-based in list order, and `capacities` lists k positive integers. Portal i can be used only as the directed edge u_i -> v_i and has capacity capacities[i].

A route from source to sink is a directed path in the graph formed by ordinary edges and a subset of portals. The portals used by a route must appear in increasing portal order; each portal may be used at most once. A route may skip portals. The bottleneck capacity of a route is the minimum capacity among the portals it uses. If a route using no portals exists, the bottleneck is None. If no route exists, return -1.

Return the minimum bottleneck capacity over all valid routes. If a route using no portals exists, return None. Otherwise return the smallest capacity value that can be the bottleneck of a valid route. If no valid route exists, return -1.

Input limits: n up to 50, k up to 32, edges up to 120, capacities positive integers up to 100. A solution must handle the largest inputs in about one second.

Worked example: n=3, source=0, sink=2, edges=[], portals=[(0, 1), (1, 2)], capacities=[7, 3]. The only valid route uses portal 0 then portal 1, so the bottleneck is min(7, 3)=3. Return 3.'''
ENTRY = "minimum_bottleneck_route_with_ordered_portals"

def brute(n, source, sink, edges, portals, capacities):
    k = len(portals)

    def reachable(edge_list):
        adj = {i: [] for i in range(n)}
        for u, v in edge_list:
            adj[u].append(v)
        seen = {source}
        stack = [source]
        while stack:
            u = stack.pop()
            if u == sink:
                return True
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        return sink in seen

    if reachable(edges):
        return None

    best = None
    for mask in range(1, 1 << k):
        chosen = [portals[i] for i in range(k) if (mask >> i) & 1]
        if reachable(list(edges) + chosen):
            cap = min(capacities[i] for i in range(k) if (mask >> i) & 1)
            if best is None or cap < best:
                best = cap
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        (2, 0, 1, [(0, 1)], [], []),
        (2, 0, 1, [], [], []),
        (3, 0, 2, [], [(0, 2)], [5]),
        (3, 0, 2, [], [(0, 1), (1, 2)], [7, 3]),
        (3, 0, 2, [(0, 1)], [(1, 2)], [9]),
        (4, 0, 3, [(0, 1), (1, 3)], [(0, 2), (2, 3)], [4, 8]),
        (4, 0, 3, [], [(0, 1), (2, 3)], [5, 5]),
        (4, 0, 3, [(1, 2)], [(0, 1), (2, 3)], [5, 5]),
        (4, 0, 3, [], [(0, 2), (1, 3)], [5, 7]),
        (5, 0, 4, [(0, 1), (1, 2), (2, 3)], [(0, 4), (3, 4)], [2, 9]),
        (3, 0, 2, [], [(0, 2)], [1]),
        (3, 0, 2, [], [(0, 2)], [100]),
        (4, 0, 3, [], [(0, 1), (1, 3), (2, 3)], [4, 6, 8]),
        (4, 0, 3, [], [(0, 2), (2, 3), (0, 3)], [8, 2, 5]),
        (5, 0, 4, [(0, 1), (1, 2), (2, 3), (3, 4)], [(0, 4)], [50]),
    ]
    while len(cases) < 30:
        n = rng.randint(2, 5)
        source = 0
        sink = n - 1
        edges = []
        for i in range(n):
            for j in range(n):
                if i < j and rng.random() < 0.2:
                    edges.append((i, j))
        k = rng.randint(0, 3)
        portals = [(rng.randint(0, n - 1), rng.randint(0, n - 1)) for _ in range(k)]
        capacities = [rng.randint(1, 9) for _ in range(k)]
        cases.append((n, source, sink, edges, portals, capacities))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 50
        source = 0
        sink = 49
        k = 32
        portals = [(i, i + 1) for i in range(k)]
        edges = [(k, sink)]
        for _ in range(80):
            u = rng.randint(0, n - 1)
            v = rng.randint(0, n - 1)
            if u != v:
                edges.append((u, v))
        capacities = [rng.randint(1, 100) for _ in range(k)]
        cases.append((n, source, sink, edges, portals, capacities))
    return cases
