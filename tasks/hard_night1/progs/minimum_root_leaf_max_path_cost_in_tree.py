import random

SPEC = '''
minimum_root_leaf_max_path_cost_in_tree(n, edges)

You are given an undirected tree with n nodes labeled 0 through n-1 and n-1 edges. edges is a list of [u, v, w], where u and v are distinct node labels and w is a positive integer edge cost. The graph is guaranteed to be a tree.

A node is a leaf if its degree in the given tree is 1. For n == 1, the single node is not counted as a leaf. Leaves are not otherwise labeled; they are inferred from the tree. Choose a root r (any node). For every leaf l, compute the sum of edge costs along the unique path from r to l. Return the minimum possible value of the maximum such path cost over all choices of r.

Rules:
- Return an integer.
- n == 0: return 0.
- n == 1: return 0.
- n == 2: return the single edge cost.
- Edge costs are positive integers.
- Sizes: 0 <= n <= 200000. Edge costs are between 1 and 10^9. A solution must handle the largest sizes in about one second.

Worked example:
minimum_root_leaf_max_path_cost_in_tree(4, [[0, 1, 2], [1, 2, 3], [2, 3, 4]])
returns 5.
'''

ENTRY = "minimum_root_leaf_max_path_cost_in_tree"


def brute(n, edges):
    if n == 0:
        return 0
    if n == 1:
        return 0

    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))

    leaves = [i for i in range(n) if len(adj[i]) == 1]

    def distances_from(start):
        dist = [None] * n
        dist[start] = 0
        stack = [start]
        while stack:
            u = stack.pop()
            for v, w in adj[u]:
                if dist[v] is None:
                    dist[v] = dist[u] + w
                    stack.append(v)
        return dist

    best = None
    for root in range(n):
        dist = distances_from(root)
        current = 0
        for leaf in leaves:
            if dist[leaf] > current:
                current = dist[leaf]
        if best is None or current < best:
            best = current
    return best


def gen_small(rng):
    return [
        (0, []),
        (1, []),
        (2, [[0, 1, 5]]),
        (2, [[0, 1, 1]]),
        (3, [[0, 1, 2], [1, 2, 3]]),
        (3, [[0, 1, 4], [0, 2, 4]]),
        (4, [[0, 1, 1], [1, 2, 1], [2, 3, 1]]),
        (4, [[0, 1, 10], [0, 2, 10], [0, 3, 10]]),
        (4, [[0, 1, 7], [1, 2, 7], [2, 3, 7]]),
        (5, [[0, 1, 1], [1, 2, 2], [2, 3, 3], [3, 4, 4]]),
        (5, [[0, 1, 9], [0, 2, 9], [1, 3, 9], [1, 4, 9]]),
        (5, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1]]),
        (6, [[0, 1, 2], [1, 2, 2], [2, 3, 2], [3, 4, 2], [4, 5, 2]]),
        (6, [[0, 1, 1], [0, 2, 1], [1, 3, 1], [1, 4, 1], [2, 5, 1]]),
        (6, [[0, 1, 100], [1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1]]),
        (6, [[0, 1, 1], [1, 2, 100], [2, 3, 1], [3, 4, 1], [4, 5, 1]]),
        (7, [[0, 1, 1], [0, 2, 1], [1, 3, 1], [1, 4, 1], [2, 5, 1], [2, 6, 1]]),
        (7, [[0, 1, 5], [1, 2, 5], [2, 3, 5], [3, 4, 5], [4, 5, 5], [5, 6, 5]]),
        (8, [[0, 1, 1], [0, 2, 1], [1, 3, 1], [1, 4, 1], [2, 5, 1], [2, 6, 1], [3, 7, 1]]),
        (8, [[0, 1, 3], [1, 2, 3], [2, 3, 3], [3, 4, 3], [4, 5, 3], [5, 6, 3], [6, 7, 3]]),
        (9, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 7, 1], [7, 8, 1]]),
        (9, [[0, 1, 2], [0, 2, 2], [1, 3, 2], [1, 4, 2], [2, 5, 2], [2, 6, 2], [3, 7, 2], [4, 8, 2]]),
        (10, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 7, 1], [7, 8, 1], [8, 9, 1]]),
        (10, [[0, 1, 7], [0, 2, 7], [1, 3, 7], [1, 4, 7], [2, 5, 7], [2, 6, 7], [3, 7, 7], [4, 8, 7], [5, 9, 7]]),
        (11, [[0, 1, 1], [1, 2, 2], [2, 3, 3], [3, 4, 4], [4, 5, 5], [5, 6, 6], [6, 7, 7], [7, 8, 8], [8, 9, 9], [9, 10, 10]]),
        (12, [[0, 1, 1], [0, 2, 2], [0, 3, 3], [0, 4, 4], [0, 5, 5], [0, 6, 6], [0, 7, 7], [0, 8, 8], [0, 9, 9], [0, 10, 10], [0, 11, 11]]),
        (12, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 7, 1], [7, 8, 1], [8, 9, 1], [9, 10, 1], [10, 11, 1]]),
        (13, [[0, 1, 1], [0, 2, 1], [1, 3, 1], [1, 4, 1], [2, 5, 1], [2, 6, 1], [3, 7, 1], [3, 8, 1], [4, 9, 1], [5, 10, 1], [6, 11, 1], [7, 12, 1]]),
        (14, [[0, 1, 2], [1, 2, 2], [2, 3, 2], [3, 4, 2], [4, 5, 2], [5, 6, 2], [6, 7, 2], [7, 8, 2], [8, 9, 2], [9, 10, 2], [10, 11, 2], [11, 12, 2], [12, 13, 2]]),
        (15, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 7, 1], [7, 8, 1], [8, 9, 1], [9, 10, 1], [10, 11, 1], [11, 12, 1], [12, 13, 1], [13, 14, 1]]),
    ]


def gen_large(rng):
    n = 200000
    max_w = 10 ** 9

    random_tree_edges = []
    for i in range(1, n):
        j = rng.randrange(i)
        random_tree_edges.append([j, i, rng.randint(1, max_w)])

    path_edges = []
    for i in range(1, n):
        path_edges.append([i - 1, i, rng.randint(1, max_w)])

    star_edges = []
    for i in range(1, n):
        star_edges.append([0, i, rng.randint(1, max_w)])

    return [
        (n, random_tree_edges),
        (n, path_edges),
        (n, star_edges),
    ]
