import random

SPEC = '''
tree_reroot_xor_path_min_batch(n, edges, weights, queries)

Input:
- n: number of nodes, 0 <= n <= 60000.
- edges: list of undirected edges [u, v]; the graph is a connected tree with n nodes and n - 1 edges.
- weights: list of n nonnegative integers, each fitting in 32 bits.
- queries: list of [root, mask, parity], at most 150 queries. root is a node index, mask is a nonnegative 32-bit integer, parity is 0 or 1.

For each query (root, mask, parity):
- Root the tree at root.
- path_xor(x) is the XOR of weights on the path from root to x, inclusive of both endpoints.
- subtree_min(x) is the minimum path_xor(y) over all y in the subtree of x, including x.
- For each child c of root, candidate(c) = subtree_min(c).
- The mask-controlled parity rule is: ((candidate(c) & mask) != 0) == bool(parity).
- Return the smallest child index c of root satisfying the rule; if no child satisfies it, return -1.

Return a list of integers, one per query, in the same order as queries.

Limits: n up to 60000, at most 150 queries, weights and masks are 32-bit nonnegative integers, parity is 0 or 1. The largest inputs must be handled in about a second.

Worked example:
tree_reroot_xor_path_min_batch(4, [(0, 1), (0, 2), (2, 3)], [5, 3, 6, 9], [(0, 6, 1)])
returns [1].
'''

ENTRY = "tree_reroot_xor_path_min_batch"


def brute(n, edges, weights, queries):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    answers = []
    for query in queries:
        root, mask, parity = query
        parent = [-1] * n
        parent[root] = root
        order = [root]
        stack = [root]
        while stack:
            x = stack.pop()
            for y in adj[x]:
                if y != parent[x] and parent[y] == -1:
                    parent[y] = x
                    order.append(y)
                    stack.append(y)

        path_xor = [0] * n
        for x in order:
            if x == root:
                path_xor[x] = weights[x]
            else:
                path_xor[x] = path_xor[parent[x]] ^ weights[x]

        subtree_min = [0] * n
        for x in reversed(order):
            best = path_xor[x]
            for y in adj[x]:
                if parent[y] == x and subtree_min[y] < best:
                    best = subtree_min[y]
            subtree_min[x] = best

        children = [y for y in adj[root] if parent[y] == root]
        chosen = -1
        for c in sorted(children):
            candidate = subtree_min[c]
            if ((candidate & mask) != 0) == bool(parity):
                chosen = c
                break
        answers.append(chosen)
    return answers


def gen_small(rng):
    tuples = [
        (0, [], [], []),
        (1, [], [7], [(0, 0, 1)]),
        (1, [], [7], [(0, 0b111, 0)]),
        (2, [(0, 1)], [3, 5], [(0, 1, 1)]),
        (3, [(0, 1), (0, 2)], [0, 1, 1], [(0, 1, 1)]),
        (2, [(0, 1)], [0, 0], [(0, 1, 1)]),
        (2, [(0, 1)], [0, 5], [(0, 0, 0)]),
        (2, [(0, 1)], [0, 2 ** 32 - 1], [(0, 2 ** 32 - 1, 1)]),
        (2, [(0, 1)], [5, 3], [(1, 1, 1)]),
        (2, [(0, 1)], [5, 3], [(1, 2, 1)]),
        (4, [(0, 1), (0, 2), (2, 3)], [5, 3, 6, 9], [(0, 6, 1)]),
    ]
    while len(tuples) < 30:
        n = rng.randint(1, 6)
        edges = []
        for i in range(1, n):
            p = rng.randint(0, i - 1)
            edges.append((p, i))
        weights = [rng.randint(0, 15) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(1, 3)):
            root = rng.randint(0, n - 1)
            mask = rng.randint(0, 15)
            parity = rng.randint(0, 1)
            queries.append((root, mask, parity))
        tuples.append((n, edges, weights, queries))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 60000
        edges = []
        for i in range(1, n):
            p = rng.randint(0, i - 1)
            edges.append((p, i))
        weights = [rng.getrandbits(32) for _ in range(n)]
        queries = []
        for _ in range(150):
            root = rng.randint(0, n - 1)
            mask = rng.getrandbits(32)
            parity = rng.randint(0, 1)
            queries.append((root, mask, parity))
        tuples.append((n, edges, weights, queries))
    return tuples
