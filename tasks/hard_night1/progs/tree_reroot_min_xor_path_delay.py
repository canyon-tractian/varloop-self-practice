import random

SPEC = '''
tree_reroot_min_xor_path_delay(n, edges, keys, heavy_threshold)

You are given an unrooted tree with vertices 0..n-1 and undirected edges. Each vertex i has a nonnegative integer key keys[i]. A vertex is heavy when keys[i] >= heavy_threshold.

For a chosen root r, define xor_depth(r, v) as the XOR of keys[u] over every vertex u on the unique path from r to v, inclusive of both endpoints. Thus xor_depth(r, r) = keys[r].

For root r, define cost(r) as the minimum xor_depth(r, v) over all heavy vertices v. If there are no heavy vertices, cost(r) is undefined.

Return a tuple (best_cost, best_root), where best_cost is the minimum cost(r) over all possible roots r, and best_root is the smallest root index achieving that minimum. If there are no heavy vertices, return (None, -1).

Input size limits: 0 <= n <= 20000; the graph is a tree, so it has n-1 edges for n >= 1; 0 <= keys[i] < 2**20; 0 <= heavy_threshold < 2**20. The solution must handle the largest sizes in about one second.

Worked example:
tree_reroot_min_xor_path_delay(4, [[0, 1], [1, 2], [1, 3]], [5, 3, 7, 9], 6)
returns (1, 0).
Heavy vertices are 2 and 3. With root 0, xor_depth(0, 2) = 5 ^ 3 ^ 7 = 1 and xor_depth(0, 3) = 5 ^ 3 ^ 9 = 15, so cost(0) = 1. Other roots have larger minimum xor depth, so the answer is (1, 0).
'''

ENTRY = "tree_reroot_min_xor_path_delay"


def brute(n, edges, keys, heavy_threshold):
    if n == 0:
        return (None, -1)

    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    heavy = [keys[i] >= heavy_threshold for i in range(n)]
    if not any(heavy):
        return (None, -1)

    best_cost = None
    best_root = None

    for r in range(n):
        depth = [0] * n
        visited = [False] * n
        stack = [r]
        visited[r] = True
        depth[r] = keys[r]

        while stack:
            u = stack.pop()
            for v in adj[u]:
                if not visited[v]:
                    visited[v] = True
                    depth[v] = depth[u] ^ keys[v]
                    stack.append(v)

        cost = None
        for i in range(n):
            if heavy[i]:
                d = depth[i]
                if cost is None or d < cost:
                    cost = d

        if cost is None:
            continue
        if best_cost is None or cost < best_cost or (cost == best_cost and r < best_root):
            best_cost = cost
            best_root = r

    if best_cost is None:
        return (None, -1)
    return (best_cost, best_root)


def gen_small(rng):
    tuples = [
        (0, [], [], 0),
        (1, [], [5], 10),
        (1, [], [5], 5),
        (2, [[0, 1]], [1, 2], 2),
        (2, [[0, 1]], [1, 2], 3),
        (3, [[0, 1], [1, 2]], [1, 2, 3], 2),
        (2, [[0, 1]], [5, 5], 5),
        (3, [[0, 1], [1, 2]], [7, 7, 7], 7),
        (4, [[0, 1], [1, 2], [1, 3]], [5, 3, 7, 9], 6),
        (4, [[0, 1], [1, 2], [2, 3]], [0, 0, 0, 0], 0),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [9, 1, 8, 2, 7], 8),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [4, 8, 2, 6, 1, 3], 5),
        (3, [[0, 1], [0, 2]], [2, 4, 6], 4),
        (4, [[0, 1], [0, 2], [0, 3]], [1, 2, 3, 4], 3),
    ]

    while len(tuples) < 25:
        n = rng.randint(0, 6)
        if n == 0:
            edges = []
            keys = []
        else:
            perm = list(range(n))
            rng.shuffle(perm)
            edges = []
            for i in range(1, n):
                u = perm[i]
                v = perm[rng.randrange(i)]
                edges.append([u, v])
            keys = [rng.randint(0, 15) for _ in range(n)]
        threshold = rng.randint(0, 15)
        tuples.append((n, edges, keys, threshold))

    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 20000
        perm = list(range(n))
        rng.shuffle(perm)
        edges = []
        for i in range(1, n):
            u = perm[i]
            v = perm[rng.randrange(i)]
            edges.append([u, v])
        keys = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        threshold = 0
        tuples.append((n, edges, keys, threshold))
    return tuples
