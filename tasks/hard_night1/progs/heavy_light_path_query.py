import random

SPEC = '''
heavy_light_path_query(n, roots, parent, values, queries)

You are given a forest of rooted trees. Nodes are numbered 0 through n-1. roots lists the roots of the trees. parent[i] is the parent of node i, or -1 for a root. Every node is reachable from exactly one root by following parent pointers. values[i] is the integer weight of node i.

For each query (kind, node), where kind is either "min" or "sum", compute the minimum or the sum of values along the inclusive path from the root of node's tree down to node. Return a list with one answer per query, in the same order.

Constraints: 0 <= n <= 200000; 0 <= len(queries) <= 200000; roots is empty when n == 0 and a nonempty list of distinct nodes otherwise; parent has length n; values has length n; -10^9 <= values[i] <= 10^9; every node is reachable from roots; every query references a valid node. The solution must handle the largest inputs in about one second.

Example: heavy_light_path_query(6, [0, 4], [-1, 0, 0, 1, -1, 4], [5, 1, 9, 3, 7, 2], [("min", 3), ("sum", 5), ("min", 2)]) returns [1, 9, 5].
'''

ENTRY = "heavy_light_path_query"

def brute(n, roots, parent, values, queries):
    answers = []
    for query in queries:
        kind, node = query
        total = 0
        best = None
        cur = node
        while cur != -1:
            v = values[cur]
            total += v
            if best is None or v < best:
                best = v
            cur = parent[cur]
        if kind == "min":
            answers.append(best)
        elif kind == "sum":
            answers.append(total)
        else:
            raise ValueError("unknown query kind")
    return answers

def gen_small(rng):
    cases = [
        (0, [], [], [], []),
        (1, [0], [-1], [7], [("min", 0), ("sum", 0)]),
        (2, [0, 1], [-1, -1], [-5, 3], [("min", 0), ("sum", 1)]),
        (3, [0], [-1, 0, 0], [4, 4, 4], [("min", 1), ("sum", 2)]),
        (3, [0], [-1, 0, 1], [-100, -100, 5], [("min", 2), ("sum", 2)]),
        (4, [0], [-1, 0, 1, 1], [10, -1, -2, 100], [("min", 2), ("sum", 3)]),
        (5, [0, 2], [-1, 0, -1, 2, 2], [1, 2, 3, 4, 5], [("min", 3), ("sum", 4)]),
        (6, [0], [-1, 0, 1, 1, 2, 2], [8, 3, 6, -7, 2, 9], [("min", 3), ("sum", 5), ("min", 5)]),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 8)
        if n == 0:
            cases.append((0, [], [], [], []))
            continue
        roots = [0]
        parent = [-1] * n
        for i in range(1, n):
            if rng.random() < 0.22:
                roots.append(i)
                parent[i] = -1
            else:
                parent[i] = rng.randint(0, i - 1)
        values = [rng.randint(-20, 20) for _ in range(n)]
        m = rng.randint(0, 6)
        queries = []
        for _ in range(m):
            kind = rng.choice(["min", "sum"])
            node = rng.randrange(n)
            queries.append((kind, node))
        cases.append((n, roots, parent, values, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        parent = [i - 1 for i in range(n)]
        roots = [0]
        values = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        queries = []
        for _ in range(200000):
            node = rng.randrange(n)
            kind = "min" if rng.random() < 0.5 else "sum"
            queries.append((kind, node))
        cases.append((n, roots, parent, values, queries))
    return cases
