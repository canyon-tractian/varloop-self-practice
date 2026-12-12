import itertools

SPEC = '''minimum_weight_stratified_dag_labeling(n, edges, node_weights, edge_weights)

You are given a directed acyclic graph on n nodes numbered 0 through n-1. edges is a list of directed edges (u, v), meaning u must be labeled before v. node_weights is a list of n positive integers. edge_weights is a list of len(edges) positive integers.

Assign to every node an integer label in {1, 2, ..., n}. Labels need not be unique. For every edge (u, v), the label of u must be strictly smaller than the label of v. The cost of assigning label x to node i is node_weights[i] * x. The cost of an edge (u, v) with labels x < y is edge_weights[index] * (y - x)^2. The total cost is the sum of all node costs and all edge costs. Return a tuple (total_cost, labels), where labels is a list of n labels in node order. If several optimal labelings exist, return any one.

Input limits: 0 <= n <= 180. edges contains at most 320 edges, all with 0 <= u < v < n. node_weights and edge_weights are positive integers at most 1000. The solution must handle the largest inputs in about one second.

Worked example: n = 2, edges = [(0, 1)], node_weights = [5, 1], edge_weights = [10]. The only valid labels are [1, 2]. Node cost is 5*1 + 1*2 = 7. Edge cost is 10*(2-1)^2 = 10. Total cost is 17. Return (17, [1, 2]).'''

ENTRY = "minimum_weight_stratified_dag_labeling"

def brute(n, edges, node_weights, edge_weights):
    best = None
    best_labels = None
    for labels in itertools.product(range(1, n + 1), repeat=n):
        valid = True
        for u, v in edges:
            if not labels[u] < labels[v]:
                valid = False
                break
        if not valid:
            continue
        cost = 0
        for i in range(n):
            cost += node_weights[i] * labels[i]
        for (u, v), c in zip(edges, edge_weights):
            cost += c * (labels[v] - labels[u]) ** 2
        if best is None or cost < best:
            best = cost
            best_labels = list(labels)
    return (best, best_labels)

def gen_small(rng):
    cases = [
        (0, [], [], []),
        (1, [], [1], []),
        (1, [], [100], []),
        (2, [(0, 1)], [1, 1], [1]),
        (2, [(0, 1)], [100, 1], [1]),
        (3, [(0, 1), (1, 2)], [1, 1, 1], [1, 1]),
        (3, [(0, 1), (0, 2), (1, 2)], [2, 3, 4], [5, 6, 7]),
        (3, [(0, 2)], [10, 20, 30], [100]),
        (4, [(0, 1), (0, 2), (1, 3), (2, 3)], [1, 2, 3, 4], [1, 2, 3, 4]),
        (4, [], [5, 5, 5, 5], []),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)], [1, 2, 3, 4, 5], [1, 1, 1, 1]),
        (5, [(0, 4)], [1, 1, 1, 1, 100], [1]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 2), (1, 3), (2, 4)], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1]),
        (4, [(0, 1), (1, 2), (2, 3), (0, 3)], [1, 1, 1, 1], [1, 1, 1, 1]),
        (5, [(u, v) for u in range(5) for v in range(u + 1, 5)], [1, 1, 1, 1, 1], [1] * 10),
    ]
    for _ in range(25):
        n = rng.randint(1, 5)
        edges = []
        for u in range(n):
            for v in range(u + 1, n):
                if rng.random() < 0.35:
                    edges.append((u, v))
        node_weights = [rng.randint(1, 9) for _ in range(n)]
        edge_weights = [rng.randint(1, 9) for _ in edges]
        cases.append((n, edges, node_weights, edge_weights))
    return cases

def gen_large(rng):
    cases = []

    n = 180
    edges = []
    seen = set()
    for u in range(n):
        for v in range(u + 1, n):
            if rng.random() < 0.018:
                e = (u, v)
                if e not in seen:
                    seen.add(e)
                    edges.append(e)
    while len(edges) < 280:
        u = rng.randrange(n - 1)
        v = rng.randrange(u + 1, n)
        e = (u, v)
        if e not in seen:
            seen.add(e)
            edges.append(e)
    node_weights = [rng.randint(1, 1000) for _ in range(n)]
    edge_weights = [rng.randint(1, 1000) for _ in edges]
    cases.append((n, edges, node_weights, edge_weights))

    n = 180
    layers = 6
    size = 30
    edges = []
    seen = set()
    for i in range(layers - 1):
        for a in range(i * size, (i + 1) * size):
            bs = rng.sample(range((i + 1) * size, (i + 2) * size), 2)
            for b in bs:
                e = (a, b)
                if e not in seen:
                    seen.add(e)
                    edges.append(e)
    node_weights = [rng.randint(1, 1000) for _ in range(n)]
    edge_weights = [rng.randint(1, 1000) for _ in edges]
    cases.append((n, edges, node_weights, edge_weights))

    n = 180
    edges = [(i, i + 1) for i in range(n - 1)]
    seen = set(edges)
    while len(edges) < 300:
        u = rng.randrange(n - 1)
        v = rng.randrange(u + 1, n)
        e = (u, v)
        if e not in seen:
            seen.add(e)
            edges.append(e)
    node_weights = [rng.randint(1, 1000) for _ in range(n)]
    edge_weights = [rng.randint(1, 1000) for _ in edges]
    cases.append((n, edges, node_weights, edge_weights))

    return cases
