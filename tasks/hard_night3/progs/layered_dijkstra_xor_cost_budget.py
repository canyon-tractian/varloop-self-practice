import random

SPEC = '''
layered_dijkstra_xor_cost_budget(n, edges, node_xor, source, sink, budget)

Find a shortest source-to-sink path in a directed graph when nodes impose XOR costs and the path XOR cost must stay below a budget.

Arguments:
- n: number of nodes, indexed 0 through n-1.
- edges: list of (u, v, w), meaning a directed edge from u to v with nonnegative integer weight w.
- node_xor: list of length n; node_xor[i] is the XOR cost of node i, an integer in [0, 255].
- source: integer in [0, n-1].
- sink: integer in [0, n-1].
- budget: integer in [0, 255].

Rules:
- A path is a sequence of node indices from source to sink, inclusive, with no repeated nodes.
- The XOR cost of a path is the bitwise XOR of node_xor[i] over every node i on the path, including source and sink.
- A path is valid only if its XOR cost is <= budget.
- The cost of a path is the sum of the weights of its edges.
- Return the valid path with minimum cost. If several valid paths have the same minimum cost, return the lexicographically smallest path by node indices.
- Return a tuple (total_weight, path), where total_weight is an integer and path is a list of node indices.
- If no valid path exists, return None.

Input limits:
- 1 <= n <= 1500.
- 0 <= len(edges) <= 9000.
- 0 <= w <= 1000 for every edge.
- 0 <= node_xor[i] <= 255.
- 0 <= budget <= 255.
- The solution must handle the largest sizes in about one second.

Worked example:
layered_dijkstra_xor_cost_budget(
    3,
    [(0, 1, 5), (1, 2, 7), (0, 2, 20)],
    [3, 5, 6],
    0,
    2,
    7
)
returns (12, [0, 1, 2]).
The path 0 -> 1 -> 2 has weight 5 + 7 = 12 and XOR cost 3 ^ 5 ^ 6 = 0 <= 7.
The direct path 0 -> 2 has weight 20 and XOR cost 3 ^ 6 = 5 <= 7, so it is not shorter.
'''

ENTRY = "layered_dijkstra_xor_cost_budget"


def brute(n, edges, node_xor, source, sink, budget):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))

    best = None

    def dfs(u, xor_cost, weight, path, visited):
        nonlocal best
        if u == sink:
            if xor_cost <= budget:
                candidate = (weight, list(path))
                if best is None or candidate < best:
                    best = candidate
            return
        for v, w in adj[u]:
            if v in visited:
                continue
            new_xor = xor_cost ^ node_xor[v]
            if new_xor > budget:
                continue
            visited.add(v)
            path.append(v)
            dfs(v, new_xor, weight + w, path, visited)
            path.pop()
            visited.remove(v)

    dfs(source, node_xor[source], 0, [source], {source})
    return best


def gen_small(rng):
    cases = [
        (2, [], [0, 0], 0, 1, 255),
        (1, [], [7], 0, 0, 0),
        (1, [], [7], 0, 0, 7),
        (1, [], [255], 0, 0, 255),
        (2, [(0, 1, 0)], [1, 1], 0, 1, 0),
        (2, [(0, 1, 5)], [1, 1], 0, 1, 0),
        (3, [(0, 1, 5), (1, 2, 5), (0, 2, 10)], [0, 0, 0], 0, 2, 0),
        (3, [(0, 1, 1), (1, 2, 1), (0, 2, 100)], [1, 2, 3], 0, 2, 3),
        (4, [(0, 1, 2), (1, 2, 2), (2, 3, 2), (0, 3, 100)], [1, 2, 4, 8], 0, 3, 15),
        (4, [(0, 2, 1), (2, 1, 1), (1, 3, 1), (0, 3, 50)], [5, 5, 5, 5], 0, 3, 0),
        (5, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1)], [0, 0, 0, 0, 0], 0, 4, 0),
        (5, [(0, 4, 1), (0, 1, 10), (1, 2, 10), (2, 3, 10), (3, 4, 10)], [9, 9, 9, 9, 9], 0, 4, 0),
    ]
    for _ in range(25):
        n = rng.randint(1, 5)
        edges = []
        for _ in range(rng.randint(0, 6)):
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u != v:
                edges.append((u, v, rng.randint(0, 20)))
        node_xor = [rng.randint(0, 15) for _ in range(n)]
        source = 0
        sink = n - 1
        budget = rng.randint(0, 15)
        cases.append((n, edges, node_xor, source, sink, budget))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1400
        edges = [(i, i + 1, 1) for i in range(n - 1)]
        while len(edges) < 8000:
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u != v:
                edges.append((u, v, rng.randint(1, 1000)))
        node_xor = [rng.randint(0, 255) for _ in range(n)]
        source = 0
        sink = n - 1
        budget = rng.randint(0, 255)
        cases.append((n, edges, node_xor, source, sink, budget))
    return cases
