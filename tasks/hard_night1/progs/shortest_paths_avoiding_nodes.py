SPEC = '''shortest_paths_avoiding_nodes(n, edges, source, forbidden): Given a directed weighted graph with nodes 0 through n-1, an edge list [(u, v, w), ...] where 0 <= u, v < n and w is a positive integer weight, and a source node, return a dictionary mapping each reachable allowed node to its shortest distance from source. Forbidden nodes may not be used as intermediate vertices or as destinations; they are omitted from the output. Allowed nodes are all nodes except forbidden nodes. If source is forbidden, return {}. If source is allowed, include source with distance 0. Nodes not reachable from source through allowed intermediate nodes are omitted. Edge weights are positive integers, so cycles do not create negative-cost shortcuts. Node labels are integers. The graph may contain cycles and may be disconnected. Input limits: 1 <= n <= 10000, 0 <= len(edges) <= 100000, 1 <= w <= 100, 0 <= source < n, and forbidden is a list of distinct node indices. The solution must handle the largest inputs in about one second. Worked example: n=4, edges=[(0, 1, 5), (0, 2, 2), (2, 1, 1), (1, 3, 1), (2, 3, 10)], source=0, forbidden=[2]. Return {0: 0, 1: 5, 3: 6}.'''
ENTRY = "shortest_paths_avoiding_nodes"

def brute(n, edges, source, forbidden):
    bad = set(forbidden)
    if source in bad:
        return {}
    dist = [None] * n
    dist[source] = 0
    for _ in range(n - 1):
        changed = False
        for u, v, w in edges:
            if u in bad or v in bad:
                continue
            if dist[u] is None:
                continue
            nd = dist[u] + w
            if dist[v] is None or nd < dist[v]:
                dist[v] = nd
                changed = True
        if not changed:
            break
    return {i: dist[i] for i in range(n) if i not in bad and dist[i] is not None}

def gen_small(rng):
    cases = [
        (1, [], 0, []),
        (1, [], 0, [0]),
        (2, [], 0, []),
        (2, [(0, 1, 7)], 0, []),
        (2, [(0, 1, 7)], 1, []),
        (3, [(0, 1, 1), (1, 2, 1)], 0, []),
        (3, [(0, 1, 1), (1, 2, 1)], 0, [1]),
        (3, [(0, 1, 1), (1, 2, 1)], 0, [2]),
        (4, [(0, 1, 3), (0, 2, 3), (1, 3, 1), (2, 3, 1)], 0, []),
        (2, [(0, 1, 2), (1, 0, 2)], 0, []),
        (3, [(0, 1, 1)], 0, [0]),
        (2, [], 0, [0, 1]),
        (4, [(0, 1, 1), (2, 3, 1)], 0, []),
        (3, [(0, 1, 1)], 0, []),
        (2, [(0, 1, 100)], 0, []),
        (2, [(0, 1, 1)], 0, []),
        (5, [(0, 1, 1), (1, 2, 2), (2, 3, 3), (3, 4, 4)], 0, []),
        (3, [(0, 1, 1), (1, 2, 1)], 0, [1]),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1)], 0, [1, 2]),
        (4, [(0, 1, 1), (1, 3, 1), (0, 2, 5), (2, 3, 1)], 0, [1]),
        (4, [(0, 1, 2), (0, 2, 4), (1, 2, 1), (2, 3, 1)], 0, []),
        (4, [(0, 1, 2), (0, 2, 4), (1, 2, 1), (2, 3, 1)], 0, [1]),
        (5, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (0, 4, 10)], 0, []),
        (5, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (0, 4, 10)], 0, [2]),
        (4, [(0, 1, 1), (0, 2, 1), (1, 3, 1), (2, 3, 1), (3, 0, 1)], 0, []),
        (6, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1), (5, 0, 1)], 0, []),
        (3, [(0, 1, 1), (1, 2, 1), (2, 0, 1)], 0, [2]),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 1, 1)], 0, [1]),
    ]
    for _ in range(6):
        n = rng.randint(1, 5)
        edge_set = set()
        for _ in range(rng.randint(0, 6)):
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u != v:
                edge_set.add((u, v))
        edges = [(u, v, rng.randint(1, 5)) for u, v in edge_set]
        forbidden = rng.sample(range(n), rng.randint(0, n))
        source = rng.randrange(n)
        cases.append((n, edges, source, forbidden))
    return cases

def gen_large(rng):
    cases = []
    n = 10000
    for forbidden_size in (0, 500, 2000):
        edge_set = set()
        while len(edge_set) < 100000:
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u != v:
                edge_set.add((u, v))
        edges = [(u, v, rng.randint(1, 100)) for u, v in edge_set]
        forbidden = rng.sample(range(1, n), forbidden_size)
        cases.append((n, edges, 0, forbidden))
    return cases
