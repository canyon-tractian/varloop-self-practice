import random

SPEC = '''
minimum_cost_flow_xor_label_route(n, edges, labels, source, sink, terminal_cost)

Find the minimum total cost of a simple directed route from source to sink.

Inputs:
- n: number of nodes, indexed 0..n-1.
- edges: list of (u, v, w), directed edges from u to v with nonnegative integer weight w.
- labels: list of n bits, each 0 or 1.
- source and sink: node indices.
- terminal_cost: nonnegative integer.

Definitions:
- A route is a simple path from source to sink; no node is visited twice.
- The route label is the XOR of labels[i] over every node i on the route, including source and sink.
- For an edge (u, v, w), let label_after be the XOR of labels over the route prefix from source through v. The edge cost is w XOR label_after.
- The terminal cost is terminal_cost XOR route_label.
- Total cost is the sum of edge costs plus the terminal cost.

Return the minimum total cost, or -1 if no route exists.

Limits:
- n <= 80, edges <= 300, labels are bits, weights and terminal_cost are in [0, 255].
- A correct solution must handle the largest inputs in about one second.

Worked example:
minimum_cost_flow_xor_label_route(3, [(0, 1, 3), (1, 2, 6), (0, 2, 4)], [1, 0, 1], 0, 2, 5)
returns 9.
'''

ENTRY = "minimum_cost_flow_xor_label_route"

def brute(n, edges, labels, source, sink, terminal_cost):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))

    best = None
    visited = [False] * n

    def rec(u, s, cost):
        nonlocal best
        if u == sink:
            total = cost + (terminal_cost ^ s)
            if best is None or total < best:
                best = total
            return
        for v, w in adj[u]:
            if visited[v]:
                continue
            visited[v] = True
            s2 = s ^ labels[v]
            rec(v, s2, cost + (w ^ s2))
            visited[v] = False

    visited[source] = True
    rec(source, labels[source], 0)
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        (1, [], [0], 0, 0, 0),
        (1, [], [1], 0, 0, 7),
        (2, [], [0, 0], 0, 1, 0),
        (2, [(0, 1, 5)], [0, 0], 0, 1, 3),
        (2, [(0, 1, 5)], [1, 1], 0, 1, 3),
        (2, [(0, 1, 5)], [1, 0], 0, 1, 3),
        (3, [(0, 1, 0), (1, 2, 0)], [0, 0, 0], 0, 2, 0),
        (3, [(0, 1, 255), (1, 2, 255), (0, 2, 255)], [1, 1, 1], 0, 2, 255),
        (3, [(0, 2, 9), (0, 1, 9), (1, 2, 9)], [1, 0, 1], 0, 2, 5),
        (4, [(0, 1, 1), (1, 2, 2), (2, 3, 3), (0, 3, 10)], [0, 1, 0, 1], 0, 3, 4),
        (4, [(0, 1, 7), (0, 2, 7), (1, 3, 7), (2, 3, 7)], [1, 1, 1, 1], 0, 3, 2),
        (5, [(0, 1, 3), (1, 2, 3), (2, 3, 3), (3, 4, 3), (0, 4, 100)], [1, 0, 1, 0, 1], 0, 4, 9),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 5)
        labels = [rng.randint(0, 1) for _ in range(n)]
        edges = []
        for u in range(n):
            for v in range(u + 1, n):
                if rng.random() < 0.25:
                    edges.append((u, v, rng.randint(0, 15)))
        source = rng.randint(0, n - 1)
        sink = rng.randint(0, n - 1)
        terminal = rng.randint(0, 15)
        cases.append((n, edges, labels, source, sink, terminal))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 70
        labels = [rng.randint(0, 1) for _ in range(n)]
        edges = []
        seen = set()
        for i in range(n - 1):
            edges.append((i, i + 1, rng.randint(0, 255)))
            seen.add((i, i + 1))
        attempts = 0
        while len(edges) < 285 and attempts < 5000:
            attempts += 1
            u = rng.randint(0, n - 2)
            v = rng.randint(u + 1, n - 1)
            if (u, v) in seen:
                continue
            seen.add((u, v))
            edges.append((u, v, rng.randint(0, 255)))
        cases.append((n, edges, labels, 0, n - 1, rng.randint(0, 255)))
    return cases
