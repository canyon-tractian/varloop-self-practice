import math

SPEC = '''
tree_path_gcd_batch_query(n, edges, queries)

You are given a rooted tree with n nodes numbered 0 through n-1, rooted at node 0.
edges is a list of (parent, child, weight) triples, where parent is the parent of child in the rooted tree.
All edge weights are positive integers.
queries is a list of (a, b) pairs.

For each query pair (a, b), consider the unique path between a and b in the rooted tree.
Return the greatest common divisor of the edge weights on that path.
If a == b, the path has no edges and the answer is 1.

Return a list of integers, one answer per query, in the same order as queries.

Input limits:
- 1 <= n <= 200000
- 0 <= len(edges) <= n - 1
- 0 <= len(queries) <= 200000
- 1 <= weight <= 1000000000
- 0 <= a, b < n

The solution must handle the largest inputs in about a second.

Example:
tree_path_gcd_batch_query(
    4,
    [(0, 1, 12), (0, 2, 18), (1, 3, 24)],
    [(3, 2), (1, 1), (0, 3)]
)
returns [6, 1, 12]
because the path from 3 to 2 has weights 24, 12, 18, whose gcd is 6;
the path from 1 to 1 has no edges, so the answer is 1;
the path from 0 to 3 has weights 12, 24, whose gcd is 12.
'''

ENTRY = "tree_path_gcd_batch_query"

def brute(n, edges, queries):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))

    answers = []
    for a, b in queries:
        if a == b:
            answers.append(1)
            continue

        parent = [-1] * n
        weight = [0] * n
        seen = [False] * n
        stack = [a]
        seen[a] = True

        while stack:
            u = stack.pop()
            if u == b:
                break
            for v, w in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    parent[v] = u
                    weight[v] = w
                    stack.append(v)

        if not seen[b]:
            answers.append(1)
            continue

        weights = []
        cur = b
        while cur != a:
            weights.append(weight[cur])
            cur = parent[cur]

        g = 0
        for w in weights:
            g = math.gcd(g, w)
        answers.append(g)

    return answers

def gen_small(rng):
    cases = [
        (1, [], [(0, 0)]),
        (2, [(0, 1, 7)], [(0, 1), (1, 1), (0, 0)]),
        (3, [(0, 1, 5), (0, 2, 10)], [(1, 2), (1, 1), (0, 2)]),
        (4, [(0, 1, 12), (0, 2, 18), (1, 3, 24)], [(3, 2), (1, 1), (0, 3)]),
        (5, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1)], [(0, 4), (2, 4), (4, 4)]),
        (6, [(0, 1, 9), (0, 2, 15), (0, 3, 21), (1, 4, 27), (1, 5, 33)], [(4, 5), (2, 3), (0, 5)]),
        (7, [(0, 1, 2), (1, 2, 4), (2, 3, 8), (3, 4, 16), (4, 5, 32), (5, 6, 64)], [(0, 6), (3, 5), (6, 0)]),
        (8, [(0, 1, 100), (0, 2, 100), (1, 3, 100), (2, 4, 100), (3, 5, 100), (4, 6, 100), (5, 7, 100)], [(3, 4), (5, 6), (7, 7)]),
    ]

    while len(cases) < 30:
        n = rng.randint(1, 7)
        edges = []
        for i in range(1, n):
            p = rng.randint(0, i - 1)
            w = rng.choice([1, 2, 3, 4, 5, 6, 7, 9, 10, 12, 15, 20, 25])
            edges.append((p, i, w))
        q = rng.randint(0, 5)
        queries = [(rng.randint(0, n - 1), rng.randint(0, n - 1)) for _ in range(q)]
        cases.append((n, edges, queries))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        edges = []
        for i in range(1, n):
            p = rng.randint(0, i - 1)
            w = rng.randint(1, 1000000000)
            edges.append((p, i, w))
        queries = [(rng.randint(0, n - 1), rng.randint(0, n - 1)) for _ in range(200000)]
        cases.append((n, edges, queries))
    return cases
