from itertools import combinations
import random

SPEC = '''
tree_xor_cover_by_paths(n, edges, labels)

You are given a tree with n nodes numbered 0..n-1. `edges` is a list of n-1 two-element lists [u, v] describing the tree edges. `labels` is a list of n bits (0 or 1), one per node.

You may remove any subset of nodes. After removal, the remaining graph is a forest. A remaining edge [u, v] is violated if the XOR of the labels along the path between u and v is 0 (equivalently labels[u] == labels[v]). Otherwise it is satisfied.

Return the minimum number of nodes that must be removed so that no remaining edge is violated. If n = 0, return 0.

Input size limits: 0 <= n <= 200000; edges has exactly n-1 entries for n >= 1; labels has length n; every label is 0 or 1; the graph is a tree. The solution must handle the largest inputs in about one second.

Worked example:
tree_xor_cover_by_paths(3, [[0, 1], [1, 2]], [1, 1, 0]) == 1
Reason: edge (0, 1) has XOR 0 and is violated unless node 0 or node 1 is removed; removing node 1 makes the remaining graph edge-free, and one removal is necessary.
'''

ENTRY = "tree_xor_cover_by_paths"


def brute(n, edges, labels):
    es = [tuple(e) for e in edges]
    for k in range(0, n + 1):
        for removed in combinations(range(n), k):
            rem = set(removed)
            ok = True
            for u, v in es:
                if u in rem or v in rem:
                    continue
                if labels[u] == labels[v]:
                    ok = False
                    break
            if ok:
                return k
    return n


def _random_tree(rng, n):
    edges = []
    for i in range(1, n):
        p = rng.randrange(i)
        edges.append([i, p])
    return edges


def _random_labels(rng, n):
    return [rng.randrange(2) for _ in range(n)]


def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [], [0]),
        (1, [], [1]),
        (2, [[0, 1]], [0, 0]),
        (2, [[0, 1]], [0, 1]),
        (2, [[0, 1]], [1, 1]),
        (3, [[0, 1], [1, 2]], [1, 1, 0]),
        (3, [[0, 1], [1, 2]], [0, 1, 0]),
        (3, [[0, 1], [1, 2]], [1, 0, 1]),
        (3, [[0, 1], [1, 2]], [1, 1, 1]),
        (4, [[0, 1], [0, 2], [0, 3]], [1, 1, 1, 1]),
        (4, [[0, 1], [0, 2], [0, 3]], [0, 1, 1, 1]),
        (4, [[0, 1], [1, 2], [2, 3]], [1, 1, 0, 0]),
        (4, [[0, 1], [1, 2], [2, 3]], [1, 0, 1, 0]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [1, 1, 1, 1, 1]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [0, 1, 0, 1, 0]),
        (5, [[0, 1], [0, 2], [1, 3], [1, 4]], [1, 1, 0, 1, 0]),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [1, 0, 1, 0, 1, 0]),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [1, 1, 0, 0, 1, 1]),
        (6, [[0, 1], [0, 2], [1, 3], [2, 4], [3, 5]], [0, 1, 1, 0, 0, 1]),
    ]
    for _ in range(25):
        n = rng.randint(1, 7)
        cases.append((n, _random_tree(rng, n), _random_labels(rng, n)))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        cases.append((n, _random_tree(rng, n), _random_labels(rng, n)))
    return cases
