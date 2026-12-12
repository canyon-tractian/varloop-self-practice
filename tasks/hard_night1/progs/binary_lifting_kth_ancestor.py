import random

SPEC = '''
binary_lifting_kth_ancestor(n, edges, root, queries)

You are given a tree with n vertices numbered 0 through n - 1. The tree is undirected and connected. `edges` is a list of n - 1 lists `[u, v]` describing the tree edges. `root` is the vertex at depth 0. `queries` is a list of `(node, k)` pairs, where `node` is a valid vertex and `k` is a nonnegative integer.

Return a list of integers of the same length as `queries`. For each `(node, k)`, return the vertex that is exactly `k` edges above `node` on the path from `node` to `root`. If `k` is greater than the depth of `node`, return -1. The root has depth 0, so `(root, 0)` returns `root`.

Input limits:
- 1 <= n <= 200000
- len(edges) == n - 1
- 0 <= root < n
- 0 <= len(queries) <= 200000
- every queried node is in [0, n - 1]
- 0 <= k <= n
- the tree is always valid and connected

The solution must handle the largest inputs in about one second.

Worked example:
binary_lifting_kth_ancestor(5, [[0, 1], [0, 2], [1, 3], [1, 4]], 0, [(3, 1), (3, 2), (4, 3), (0, 0)])
returns [1, 0, -1, 0]
'''

ENTRY = "binary_lifting_kth_ancestor"

def brute(n, edges, root, queries):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    parent = [-1] * n
    depth = [0] * n
    seen = [False] * n
    stack = [root]
    seen[root] = True

    while stack:
        u = stack.pop()
        for v in adj[u]:
            if not seen[v]:
                seen[v] = True
                parent[v] = u
                depth[v] = depth[u] + 1
                stack.append(v)

    answers = []
    for node, k in queries:
        if k < 0 or k > depth[node]:
            answers.append(-1)
            continue
        current = node
        for _ in range(k):
            current = parent[current]
        answers.append(current)
    return answers

def gen_small(rng):
    cases = [
        (1, [], 0, [(0, 0)]),
        (1, [], 0, [(0, 1)]),
        (2, [[0, 1]], 0, [(1, 1), (0, 1), (1, 0)]),
        (2, [[0, 1]], 1, [(0, 1), (1, 0), (0, 2)]),
        (3, [[0, 1], [1, 2]], 2, [(0, 2), (2, 0), (2, 1), (1, 1)]),
        (4, [[0, 1], [1, 2], [1, 3]], 1, [(2, 1), (3, 1), (0, 2), (2, 2)]),
        (4, [[0, 1], [1, 2], [1, 3]], 0, [(2, 2), (3, 2), (1, 1), (0, 0)]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], 4, [(0, 4), (4, 0), (1, 3), (2, 3)]),
        (5, [[0, 1], [1, 2], [2, 3], [2, 4]], 2, [(0, 1), (3, 1), (4, 1), (2, 0), (0, 2)]),
    ]

    for _ in range(18):
        n = rng.randint(1, 6)
        connected = [0]
        unvisited = list(range(1, n))
        edges = []
        while unvisited:
            a = rng.choice(connected)
            b = rng.choice(unvisited)
            edges.append([a, b])
            unvisited.remove(b)
            connected.append(b)

        root = rng.randrange(n)
        m = rng.randint(0, 4)
        queries = []
        for _ in range(m):
            node = rng.randrange(n)
            k = rng.randint(0, n + 1)
            queries.append((node, k))
        cases.append((n, edges, root, queries))

    return cases

def gen_large(rng):
    n = 200000
    edges = [[i, i + 1] for i in range(n - 1)]
    queries_root_zero = [(i, i) for i in range(n)]
    queries_root_end = [(i, n - 1 - i) for i in range(n)]
    queries_too_high = [(i, n - 1) for i in range(n)]
    return [
        (n, edges, 0, queries_root_zero),
        (n, edges, n - 1, queries_root_end),
        (n, edges, 0, queries_too_high),
    ]
