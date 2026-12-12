SPEC = '''
tree_reroot_xor_cutoff_count(n, edges, weights, queries)

You are given a labeled tree on n nodes numbered 0 through n-1. edges is a list of undirected edges as [u, v]. weights is a list of n nonnegative integers, one xor weight per node. For a chosen root r, the path xor from r to node v is the xor of weights[u] for every node u on the unique path from r to v, including both r and v.

queries is a list of [root, cutoff] pairs. For each query, return the number of nodes v in [0, n-1] whose path xor from root is at most cutoff.

Return a list of integers, one per query, in the same order as queries.

Rules:
- The graph is always a tree.
- weights and cutoffs are nonnegative integers.
- n may be 0; then edges, weights, and queries must be empty and the return value is [].
- Input size limits: n <= 50000, len(queries) <= 5000, weights and cutoffs < 2^20.
- The solution must handle the largest sizes in about a second.

Worked example:
tree_reroot_xor_cutoff_count(4, [[0, 1], [1, 2], [1, 3]], [1, 2, 4, 8], [[0, 3], [1, 5]])
returns [2, 2].
From root 0, path xors are [1, 3, 7, 11]; at most 3 are nodes 0 and 1, so the first answer is 2.
From root 1, path xors are [3, 2, 6, 10]; at most 5 are nodes 0 and 1, so the second answer is 2.
'''

ENTRY = "tree_reroot_xor_cutoff_count"

def brute(n, edges, weights, queries):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    answers = []
    for root, cutoff in queries:
        seen = [False] * n
        path_xor = [0] * n
        seen[root] = True
        path_xor[root] = weights[root]
        stack = [(root, weights[root])]
        while stack:
            u, x = stack.pop()
            for v in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    y = x ^ weights[v]
                    path_xor[v] = y
                    stack.append((v, y))
        answers.append(sum(1 for i in range(n) if path_xor[i] <= cutoff))
    return answers

def gen_small(rng):
    tuples = [
        (0, [], [], []),
        (1, [], [0], [[0, 0]]),
        (1, [], [9], [[0, 8], [0, 9], [0, 10]]),
        (2, [[0, 1]], [5, 5], [[0, 0], [0, 5], [0, 10], [1, 5]]),
        (2, [[0, 1]], [0, 0], [[0, 0], [1, 0]]),
        (3, [[0, 1], [1, 2]], [1, 2, 4], [[0, 7], [2, 7], [1, 3]]),
        (3, [[0, 1], [0, 2]], [7, 7, 7], [[0, 14], [1, 14], [2, 14]]),
        (4, [[0, 1], [1, 2], [1, 3]], [1, 2, 4, 8], [[0, 3], [1, 5]]),
        (4, [[0, 1], [1, 2], [1, 3]], [0, 0, 0, 0], [[0, 0], [3, 0]]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [1, 2, 4, 8, 16], [[0, 31], [4, 31], [2, 7]]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [1, 1, 1, 1, 1], [[0, 0], [0, 1], [4, 0]]),
        (6, [[0, 1], [0, 2], [1, 3], [2, 4], [3, 5]], [1, 2, 4, 8, 16, 32], [[0, 63], [5, 63], [3, 15]]),
    ]
    for _ in range(20):
        n = rng.randint(1, 6)
        edges = []
        for i in range(1, n):
            p = rng.randint(0, i - 1)
            edges.append([p, i])
        weights = [rng.randint(0, 15) for _ in range(n)]
        queries = [[rng.randrange(n), rng.randint(0, 15)] for _ in range(rng.randint(0, 4))]
        tuples.append((n, edges, weights, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 50000
        edges = []
        for i in range(1, n):
            p = rng.randrange(i)
            edges.append([p, i])
        weights = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        queries = [[rng.randrange(n), rng.randint(0, (1 << 20) - 1)] for _ in range(5000)]
        tuples.append((n, edges, weights, queries))
    return tuples
