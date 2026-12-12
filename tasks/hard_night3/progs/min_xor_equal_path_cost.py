SPEC = '''
min_xor_equal_path_cost(n, edges, source, sink, target)

You are given a directed graph with n vertices numbered 0 through n - 1. The list `edges` contains tuples `(u, v, cost, label)` meaning there is a directed edge from `u` to `v` with positive integer cost `cost` and label `label`. `source` and `sink` are vertex indices. `target` is an integer.

Return the minimum total cost of a path from `source` to `sink` whose edge labels have xor equal to `target`. If no such path exists, return -1.

Rules:
- Edge labels and `target` are integers in the range 0 through 15.
- Costs are positive integers up to 10^9.
- The graph may contain cycles.
- Return a single integer.

Input size limits:
- 1 <= n <= 2000
- 0 <= len(edges) <= 20000
- 0 <= source, sink < n
- 0 <= target <= 15
- The solution must handle the largest sizes in about a second.

Worked example:
min_xor_equal_path_cost(3, [(0, 1, 5, 3), (1, 2, 7, 3), (0, 2, 100, 0)], 0, 2, 0)
returns 12, because the path 0 -> 1 -> 2 has cost 5 + 7 = 12 and label xor 3 ^ 3 = 0, while the direct edge has cost 100.
'''

ENTRY = "min_xor_equal_path_cost"


def brute(n, edges, source, sink, target):
    adj = [[] for _ in range(n)]
    for u, v, cost, label in edges:
        adj[u].append((v, cost, label))

    if source == sink:
        return 0 if target == 0 else -1

    best = None
    visited = [False] * n

    def dfs(u, cost, xor):
        nonlocal best
        if u == sink:
            if xor == target:
                if best is None or cost < best:
                    best = cost
            return
        for v, c, l in adj[u]:
            if visited[v]:
                continue
            visited[v] = True
            dfs(v, cost + c, xor ^ l)
            visited[v] = False

    visited[source] = True
    dfs(source, 0, 0)
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        (2, [], 0, 1, 0),
        (1, [], 0, 0, 0),
        (1, [], 0, 0, 5),
        (2, [(0, 1, 5, 3)], 0, 1, 3),
        (2, [(0, 1, 5, 3)], 0, 1, 4),
        (3, [(0, 1, 1, 1), (1, 2, 1, 1)], 0, 2, 0),
        (3, [(0, 1, 1, 1), (1, 2, 1, 1)], 0, 2, 1),
        (3, [(0, 1, 10, 7), (1, 2, 10, 7), (0, 2, 100, 0)], 0, 2, 0),
        (4, [(0, 1, 1, 1), (0, 2, 1, 2), (1, 3, 1, 2), (2, 3, 1, 1)], 0, 3, 3),
        (4, [(0, 1, 5, 0), (1, 3, 5, 0), (0, 2, 5, 0), (2, 3, 5, 0)], 0, 3, 0),
        (3, [(0, 1, 1, 15), (1, 2, 1, 15)], 0, 2, 0),
        (3, [(0, 1, 1, 15), (1, 2, 1, 15)], 0, 2, 15),
        (5, [(0, 1, 2, 1), (1, 2, 2, 2), (2, 3, 2, 4), (3, 4, 2, 8)], 0, 4, 15),
        (5, [(0, 1, 2, 1), (1, 2, 2, 2), (2, 3, 2, 4), (3, 4, 2, 8)], 0, 4, 14),
        (4, [(0, 1, 1, 0), (1, 2, 1, 0), (2, 3, 1, 0), (0, 3, 100, 0)], 0, 3, 0),
        (4, [(0, 1, 1, 8), (1, 2, 1, 8), (2, 3, 1, 8), (0, 3, 100, 8)], 0, 3, 8),
        (6, [(0, 1, 1, 1), (1, 2, 1, 1), (2, 3, 1, 1), (3, 4, 1, 1), (4, 5, 1, 1)], 0, 5, 0),
        (6, [(0, 1, 1, 1), (1, 2, 1, 1), (2, 3, 1, 1), (3, 4, 1, 1), (4, 5, 1, 1)], 0, 5, 1),
        (4, [(0, 1, 1, 3), (1, 2, 1, 3), (2, 3, 1, 3)], 0, 3, 3),
        (4, [(0, 1, 1, 3), (1, 2, 1, 3), (2, 3, 1, 3)], 0, 3, 0),
        (5, [(0, 1, 1, 1), (1, 2, 1, 2), (2, 3, 1, 4), (3, 4, 1, 8), (0, 4, 100, 15)], 0, 4, 15),
        (5, [(0, 1, 1, 1), (1, 2, 1, 2), (2, 3, 1, 4), (3, 4, 1, 8), (0, 4, 100, 15)], 0, 4, 14),
        (4, [(0, 1, 1, 0), (1, 2, 1, 0), (2, 3, 1, 0), (3, 0, 1, 0)], 0, 3, 0),
        (4, [(0, 1, 1, 1), (1, 2, 1, 1), (2, 3, 1, 1), (3, 0, 1, 1)], 0, 3, 1),
        (4, [(0, 1, 1, 1), (1, 2, 1, 1), (2, 3, 1, 1), (3, 0, 1, 1)], 0, 3, 0),
        (3, [(0, 1, 1, 0), (1, 2, 1, 0), (0, 2, 2, 0)], 0, 2, 0),
        (3, [(0, 1, 1, 0), (1, 2, 1, 0), (0, 2, 2, 0)], 0, 2, 1),
    ]

    for _ in range(10):
        n = rng.randint(1, 5)
        m = rng.randint(0, 8)
        edges = []
        for _ in range(m):
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u == v:
                continue
            edges.append((u, v, rng.randint(1, 20), rng.randint(0, 7)))
        cases.append((n, edges, rng.randrange(n), rng.randrange(n), rng.randint(0, 7)))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        unit_labels = [rng.randint(0, 15) for _ in range(n - 1)]
        edges = [(i, i + 1, rng.randint(1, 10 ** 9), unit_labels[i]) for i in range(n - 1)]

        while len(edges) < 20000:
            i = rng.randrange(n - 1)
            k = rng.randint(2, 10)
            j = i + k
            if j >= n:
                continue
            edges.append((i, j, rng.randint(1, 10 ** 9), rng.randint(0, 15)))

        target = 0
        for label in unit_labels:
            target ^= label

        cases.append((n, edges, 0, n - 1, target))
    return cases
